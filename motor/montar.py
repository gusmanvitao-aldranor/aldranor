"""python motor/montar.py episodios/ep03  ->  episodios/ep03/saida/video.mp4"""
import sys,os,json,shutil,subprocess,math,glob,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import voz,som
from tela import *
MOV={'aproxima','afasta','sobe','desce','esquerda','direita','parado'};EFT={'chuva','brasas','neve','poeira','neblina','sem_fogo','escuro'};GOLPE={'tremor','clarao','apaga'}
CORES={'Aldrava':OR,'Íria':OR,'Bento':OR,'Dália':OR,'Ana':OR,'Norvão':AZ,'Noro':AZ,'Tito':AZ,'Runa':AZ,'Jonas':AZ,'Aldranor':AM,'Irinor':AM}
def confere(p,R):
    E=[]
    for i,c in enumerate(R['cenas'],1):
        if not os.path.exists(f"{p}/artes/{c.get('img','')}"):E.append(f"cena {i}: falta a imagem {c.get('img')}")
        if c.get('mov','aproxima') not in MOV:E.append(f"cena {i}: movimento {c['mov']} nao existe")
        E+=[f'cena {i}: efeito {e} nao existe' for e in c.get('efeitos',[]) if e not in EFT]
        E+=[f"cena {i}: golpe {g.get('tipo')} nao existe" for g in c.get('golpes',[]) if g.get('tipo') not in GOLPE]
        E+=[f"cena {i}: som {s.get('som')} nao existe" for s in c.get('sons',[]) if s.get('som') not in som.EF]
        E+=[f'cena {i}: ambiente {a} nao existe' for a in c.get('ambientes',[]) if a not in som.AMB]
        for g in c.get('golpes',[])+c.get('sons',[])+[c.get('titulo',{})]:
            q=g.get('em') if g else None
            if isinstance(q,str) and voz.limpo(q) not in [voz.limpo(x) for x in c.get('fala','').split()]:E.append(f"cena {i}: a palavra '{q}' nao esta na fala")
    if not os.path.exists(f"{som.AQUI}/musica/{R.get('musica','cordas')}.mp3"):E.append('musica nao existe')
    if E:sys.exit('ROTEIRO COM ERRO\n'+'\n'.join(E))
def plano(R,T):
    L=[];t=0
    for i,c in enumerate(R['cenas']):
        k=str(i+1);f=c.get('fala','');pre=c.get('antes',.35);w=voz.casa(f,T[k]['w']) if f else [];d=T[k]['d'] if f else 0;pal=[voz.limpo(x) for x in f.split()]
        dur=round((pre+d+c.get('depois',.55))*FPS)/FPS
        def q(x,p=0):
            if x is None:return p
            if isinstance(x,(int,float)):return min(float(x),dur-.05) if x>=0 else max(0,dur+x)
            return pre+w[pal.index(voz.limpo(x))]
        cap=voz.quebra(f);cp=[(pre+w[a],pre+w[cap[j+1][0]] if j+1<len(cap) else pre+d+.3,tx) for j,(a,tx) in enumerate(cap)]
        L.append(dict(c,k=k,t0=t,d=dur,pre=pre,cap=cp,golpes=[dict(g,t=q(g.get('em'))) for g in c.get('golpes',[])],sons=[dict(s,t=q(s.get('em'))+s.get('atraso',0)) for s in c.get('sons',[])],tit=dict(c['titulo'],t=q(c['titulo'].get('em'),.15)) if c.get('titulo') else None));t+=dur
    return L,t
def quadro(c,im,fogo,t,cores):
    d=c['d'];u=t/d;ef=c.get('efeitos',[]);fr=im.copy()
    if fogo:fogo(fr,t)
    m=c.get('mov','aproxima');fx,fy=c.get('foco',[.5,.4]);z,x,y=1.06,.5,.5;s=u*u*(3-2*u)*.5+u*.5
    if m=='aproxima':z=1.02+.17*s;x,y=.5+(fx-.5)*s,.5+(fy-.5)*s
    elif m=='afasta':z=1.20-.18*s;x,y=fx+(.5-fx)*s,fy+(.5-fy)*s
    elif m in('sobe','desce'):z=1.16;v=s if m=='desce' else 1-s;y=.43+.14*v;x=fx
    elif m in('esquerda','direita'):z=1.18;v=s if m=='direita' else 1-s;x=.42+.16*v;y=fy
    sx=sy=0
    for g in c['golpes']:
        q=t-g['t']
        if g['tipo']=='tremor' and 0<=q<.7:a=20*g.get('forca',1)*math.exp(-q*6);sx+=a*math.sin(q*85);sy+=a*math.cos(q*71);z+=.03*math.exp(-q*7)
    fr=cam(fr,x*W,y*H,z,sx,sy)
    if 'neblina' in ef:neblina(fr,t+c['t0'])
    if 'chuva' in ef:chuva(fr,t)
    for p in('brasas','neve','poeira'):
        if p in ef:particulas(fr,t,p)
    if 'escuro' in ef:fr=esc(fr,.62)
    for g in c['golpes']:
        q=t-g['t']
        if g['tipo']=='clarao' and 0<=q<.35:fr=cv2.addWeighted(fr,1,np.full_like(fr,255),.75*(1-q/.35)**2,0)
        if g['tipo']=='apaga' and q>=0:fr=esc(fr,max(.0,1-q/.35))
    if c['tit'] and t>=c['tit']['t']:titulo(fr,c['tit']['linhas'],lp(t,c['tit']['t'],c['tit']['t']+.18))
    if t<.10 and c.get('entrada')!='corte':fr=esc(fr,.35+6.5*t)
    if c.get('saida')=='preto' and t>d-.35:fr=esc(fr,max(0,(d-t)/.35))
    legenda(fr,c['cap'],t,cores);return np.ascontiguousarray(fr)
def cena(a):
    p,c,cores=a;o=f"{p}/saida/c{int(c['k']):02d}.mp4";im=carrega(f"{p}/artes/{c['img']}");fogo=None if 'sem_fogo' in c.get('efeitos',[]) else Fogo(im)
    if fogo and not fogo.z:fogo=None
    q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
    n=round(c['d']*FPS)
    for i in range(n):q.stdin.write(quadro(c,im,fogo,i/FPS,cores).tobytes())
    q.stdin.close();assert q.wait()==0;os.replace(o+'.tmp.mp4',o);print('cena',c['k'],round(n/30,1),'s',flush=True);return o
def main():
    p=sys.argv[1].rstrip('/');os.makedirs(f'{p}/artes',exist_ok=True);[shutil.copy(f,f'{p}/artes/') for f in sorted(glob.glob(f'entrada/{os.path.basename(p)}/*.png'))];R=json.load(open(f'{p}/roteiro.json'));confere(p,R)
    if '--confere' in sys.argv:return print('roteiro ok')
    os.makedirs(f'{p}/saida',exist_ok=True);F={str(i):c['fala'] for i,c in enumerate(R['cenas'],1) if c.get('fala')};nomes=list(CORES)+R.get('nomes',[]);cores={**{x:AM for x in R.get('destaques',[])},**CORES}
    b=voz.grava(F,f'{p}/voz',nomes);T=voz.apara(F,f'{p}/voz',nomes);L,tot=plano(R,T);print('duracao',round(tot,1),flush=True)
    if tot<R.get('minimo',62):sys.exit(f'VIDEO CURTO: {tot:.1f}s')
    with ProcessPoolExecutor(os.cpu_count()) as ex:V=list(ex.map(cena,[(p,c,cores) for c in L]))
    A=[]
    for c in L:
        for n in c.get('ambientes',[]):
            if A and any(a[2]==n and abs(a[1]-c['t0']-.4)<.01 for a in A):
                for a in A:
                    if a[2]==n and abs(a[1]-c['t0']-.4)<.01:a[1]=min(tot,c['t0']+c['d']+.4)
            else:A.append([max(0,c['t0']-.2),min(tot,c['t0']+c['d']+.4),n])
    vol=[]
    for c in L:v=c.get('volume',1);vol+=[(c['t0']+.4,v),(c['t0']+c['d']-.4,v)]
    som.mistura(tot,[(c['t0']+c['pre'],f"{p}/voz/{c['k']}_ok.wav") for c in L if c.get('fala')],[(c['t0']+s['t'],s['som'],s.get('ganho',1)) for c in L for s in c['sons']],A,R.get('musica','cordas'),[(0,vol[0][1])]+vol,f'{p}/saida/som.wav')
    open(f'{p}/saida/l.txt','w').write(''.join(f"file '{os.path.basename(v)}'\n" for v in V))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',f'{p}/saida/l.txt','-i',f'{p}/saida/som.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',f'{p}/saida/video.mp4'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{p}/saida/video.mp4','-vf',f'fps=1/{max(1,tot/12):.3f},scale=216:-1,tile=12x1','-frames:v','1',f'{p}/saida/folha.jpg'],check=True)
    json.dump(dict(duracao=round(tot,1),vozes=b),open(f'{p}/saida/relatorio.json','w'),ensure_ascii=False,indent=1);print('PRONTO',f'{p}/saida/video.mp4')
if __name__=='__main__':main()
