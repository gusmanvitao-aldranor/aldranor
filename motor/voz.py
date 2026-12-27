"""grava as falas com o narrador, em portugues do Brasil, e confere cada tomada"""
import os,sys,json,re,unicodedata,difflib,subprocess,gc,numpy as np
AQUI=os.path.dirname(os.path.abspath(__file__))
REF="Dizem que, naquela noite, a tempestade não parava. O velho rei tinha medo de dormir, e todo mundo sabia disso. De repente, bateram na porta. Três batidas. E ninguém teve coragem de abrir."
RITMO=.92;SEM=(3,7,11,15,21,29)
def limpo(s):
    s=re.sub(r'\bjota\b','j',s.lower().replace('para ','pra '));return re.sub(r'\s+',' ',re.sub('[^a-z ]',' ',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode())).strip()
def falado(s):return re.sub(r'\bJ\b','Jota',s)
class Ouvido:
    def __init__(s,nomes):
        from faster_whisper import WhisperModel
        from transformers import Wav2Vec2ForSequenceClassification as A,Wav2Vec2FeatureExtractor as X
        s.w=WhisperModel('small',compute_type='int8');n='lgris/portuguese-accent-classifier';s.a=A.from_pretrained(n).eval();s.x=X.from_pretrained(n);s.p=', '.join(nomes)+'.'
    def brasil(s,a):
        import torch
        with torch.no_grad():return torch.softmax(s.a(**s.x(a,sampling_rate=16000,return_tensors='pt')).logits,-1)[0,0].item()
    def texto(s,a,pal=False):return list(s.w.transcribe(a,language='pt',initial_prompt=s.p,word_timestamps=pal)[0])
    def nota(s,f,fala):
        import librosa
        a,_=librosa.load(f,sr=16000);S=s.texto(a);t=' '.join(x.text.strip() for x in S);r=difflib.SequenceMatcher(None,limpo(fala),limpo(t),autojunk=False).ratio();m=len(a)//2
        b=s.brasil(a);p=min(s.brasil(a[:max(m,32000)]),s.brasil(a[-max(m,32000):]));lp=sum(x.avg_logprob for x in S)/max(1,len(S))
        return dict(texto=t,igual=round(r,3),br=round(b,2),br_min=round(p,2),nota=r+.06*lp+.08*p-(1 if b<.8 else 0))
def grava(falas,saida,nomes):
    os.makedirs(saida+'/t',exist_ok=True);falta=[k for k in falas if not os.path.exists(f'{saida}/{k}.wav')];boa={}
    if falta:
        import torch,soundfile as sf
        from qwen_tts import Qwen3TTSModel
        torch.set_num_threads(os.cpu_count());o=Ouvido(nomes)
        m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base',device_map='cpu',dtype=torch.bfloat16);p=m.create_voice_clone_prompt(ref_audio=f'{AQUI}/voz/narrador.wav',ref_text=REF)
        for i,se in enumerate(SEM):
            for k in list(falta):
                torch.manual_seed(se);w,sr=m.generate_voice_clone(text=falado(falas[k]),language='Portuguese',voice_clone_prompt=p,max_new_tokens=int(12.5*(3+len(falas[k])*.085)))
                f=f'{saida}/t/{k}_{se}.wav';sf.write(f,w[0],sr);g=f[:-4]+'r.wav';subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af',f'atempo={RITMO}',g],check=True)
                n=o.nota(g,falas[k]);n['f']=g;print('voz',k,'tomada',i+1,'igual',n['igual'],'BR',n['br'],n['texto'],flush=True)
                if k not in boa or n['nota']>boa[k]['nota']:boa[k]=n
                if boa[k]['igual']>=(.995 if i<3 else .985) and boa[k]['br']>=.9 and boa[k]['br_min']>=(.5 if i<4 else 0):falta.remove(k)
            if not falta or (i>=3 and all(boa[k]['igual']>=.95 and boa[k]['br']>=.8 for k in falta)):break
        for k,n in boa.items():os.replace(n['f'],f'{saida}/{k}.wav')
        del m,o;gc.collect()
    return boa
def apara(falas,saida,nomes):
    "tira silencio sobrando e acha o tempo de cada palavra"
    import librosa,soundfile as sf
    T=f'{saida}/tempos.json'
    if os.path.exists(T):return json.load(open(T))
    o=Ouvido(nomes);R={}
    for k in falas:
        a,_=librosa.load(f'{saida}/{k}.wav',sr=44100);iv=[i for i in librosa.effects.split(a,top_db=34,frame_length=2048,hop_length=512) if i[1]-i[0]>1800];q=[];pe=0
        for n,(s,e) in enumerate(iv):
            s=max(pe,s-1323);e=min(len(a),e+2646)
            if n:q.append(np.zeros(int(min((s-pe)/44100,.42)*44100)))
            x=a[s:e].copy();r=min(400,len(x)//4);x[:r]*=np.linspace(0,1,r);x[-r:]*=np.linspace(1,0,r);q.append(x);pe=e
        b=np.concatenate(q);sf.write(f'{saida}/{k}_ok.wav',b,44100,subtype='PCM_16')
        R[k]=dict(d=len(b)/44100,w=[(round(float(w.start),2),round(float(w.end),2),w.word.strip()) for s in o.texto(librosa.resample(b,orig_sr=44100,target_sr=16000),True) for w in s.words])
    json.dump(R,open(T,'w'));return R
def casa(fala,w):
    "tempo de cada palavra do roteiro, usando o que foi ouvido"
    a=[limpo(x) for x in fala.split()];b=[limpo(x[2]) for x in w];m={}
    for bl in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for i in range(bl.size):m[bl.a+i]=w[bl.b+i][0]
    if 0 not in m:m[0]=0.
    k=sorted(m);u=w[-1][1] if w else 1;return [float(np.interp(i,k+[len(a)],[m[q] for q in k]+[max(u,m[k[-1]]+.2)])) for i in range(len(a))]
def quebra(fala,tam=30):
    "divide a fala em legendas curtas, respeitando a pontuacao; devolve (indice da palavra, texto)"
    w=fala.split();o=[];i=0
    while i<len(w):
        j=i+1
        while j<len(w) and len(' '.join(w[i:j+1]))<=tam and w[j-1][-1] not in '.!?:;,':j+=1
        if j<len(w) and w[j-1][-1] not in '.!?:;,' and w[j-1].lower() in('o','a','e','de','do','da','que','um','uma','no','na','os','as','em','por','com','se','seu','sua') and j-i>1:j-=1
        o.append((i,' '.join(w[i:j])));i=j
    return o
