"""mistura voz, uma musica continua, ambientes e efeitos"""
import numpy as np,wave,functools,os,librosa
from scipy.signal import butter,sosfilt,fftconvolve
AQUI=os.path.dirname(os.path.abspath(__file__));SR=44100
# nome -> camadas (arquivo, volume, velocidade, eco, corte agudo)
EF={'batida':[('batida',.85,.8,.9,None),('batida2',.47,.8,.9,1500),('grave',.3,.8,.6,500)],'boom':[('boom',.65,1,.3,None),('boom2',.4,1,.4,None)],'tambor':[('tambor',.45,1,.5,None),('grave',.18,1,.4,700)],
'pedra':[('pedra',.4,.9,.4,None),('batida',.28,.9,.3,None)],'impacto':[('impacto',.55,1,.5,None),('boom',.5,1,.3,None)],'sino':[('sino',.32,1,.5,None)],'trovao':[('trovao',.35,1,.2,None)],'porta':[('porta',.7,.7,.9,None),('impacto',.5,1,.6,None),('boom',.6,1,.3,None)],
'portao':[('portao',.4,1,.5,None),('corrente',.12,1,.4,None)],'corrente':[('corrente',.18,1,.4,None)],'racha':[('racha',.55,1,.6,None),('boom',.4,1,.3,None)],'desaba':[('desaba',.4,1,.5,None),('impacto',.35,1,.5,None)],'espada':[('espada',.3,1,.8,None)],'trompa':[('trompa',.3,1,.5,None)],
'suspiro':[('suspiro',.33,.92,1.1,None)],'sussurro':[('sussurro',.14,.85,1.2,None)],'coracao':[('coracao',.5,1,.3,None)],'subida':[('subida',.22,1,.4,6000)],'papel':[('papel',.16,1,.2,None)],'rangido':[('rangido',.16,1,.6,None)],'flecha':[('flecha',.15,1,.3,None)],'fogo_pega':[('fogo_pega',.35,.7,.4,None)],'timbal':[('timbal',.42,1,.5,None)]}
AMB={'vento':.036,'chuva':.030,'fogo':.028,'floresta':.022,'multidao':.022,'passos':.030,'batalha':.060,'masmorra':.050,'obra':.040}
PICO={'subida'};DO_COMECO={'coracao','sussurro','suspiro','papel','trompa'}
def fl(s,lo=None,hi=None):
    if lo:s=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),s,axis=0)
    if hi:s=sosfilt(butter(2,hi,'low',fs=SR,output='sos'),s,axis=0)
    return s
@functools.lru_cache(None)
def abre(f):
    a,_=librosa.load(f,sr=SR,mono=False);a=np.stack([a,a]) if a.ndim==1 else a[:2];return a.T.astype(float)
def mistura(T,vozes,efeitos,ambientes,musica,volumes,saida):
    """vozes[(t,wav)] efeitos[(t,nome,ganho)] ambientes[(t0,t1,nome)] volumes[(t,v)]"""
    N=int(T*SR);rng=np.random.default_rng(5);fx,wet,amb,vo=np.zeros((N,2)),np.zeros((N,2)),np.zeros((N,2)),np.zeros(N)
    def soma(b,s,t,eco=0):
        i=int(t*SR)
        if i<0:s=s[-i:];i=0
        s=s[:max(0,N-i)];b[i:i+len(s)]+=s
        if eco:wet[i:i+len(s)]+=s*eco
    for t,n,g in efeitos:
        for f,v,r,eco,hi in EF[n]:
            s=abre(f'{AQUI}/sons/{f}.mp3')
            if r!=1:q=np.arange(0,len(s)-1,r);s=np.stack([np.interp(q,np.arange(len(s)),s[:,c]) for c in(0,1)],1)
            s=fl(s,None,hi).copy();e=np.abs(s).max(1);s*=v*g/e.max();j=0 if n in DO_COMECO else int(np.argmax(e)) if n in PICO else int(np.argmax(e>.6*e.max()))
            m=min(int(.25*SR),len(s)//2);s[-m:]*=np.linspace(1,0,m)[:,None];z=min(200,len(s)//4);s[:z]*=np.linspace(0,1,z)[:,None];soma(fx,s,t-j/SR,eco)
    for t0,t1,n in ambientes:
        s=abre(f'{AQUI}/sons/amb_{n}.mp3').copy();L=int((t1-t0)*SR);X=min(int(.5*SR),len(s)//4);f=np.sqrt(np.linspace(0,1,X))[:,None];s[:X]*=f;s[-X:]*=f[::-1];o=np.zeros((L+len(s),2));i=0
        while i<L:o[i:i+len(s)]+=s;i+=len(s)-X
        o=o[:L];o*=AMB[n]/np.sqrt((o**2).mean());q=np.arange(L)/SR;soma(amb,o*np.minimum(np.minimum(1,q/.6),((t1-t0-q)/.8).clip(0,1))[:,None],t0)
    for t,f in vozes:
        a,_=librosa.load(f,sr=SR);a=fl(a.astype(float),55);a=np.tanh(a/np.sqrt((a[np.abs(a)>.02]**2).mean())*.36)*.64;a=a+.45*fl(a,1800,6500);i=int(t*SR);a=a[:N-i];vo[i:i+len(a)]+=a
    m=abre(f'{AQUI}/musica/{musica}.mp3');rm=np.sqrt(fftconvolve((m**2).mean(1),np.ones(SR)/SR,'same').clip(0));m=m[max(0,int(np.argmax(rm>.35*np.median(rm)))-SR//2):]
    while len(m)<N+SR:X=3*SR;r=np.sqrt(np.linspace(0,1,X))[:,None];a=m[:-4*SR];b=m[min(len(m)//3,40*SR):];m=np.concatenate([a[:-X],a[-X:]*r[::-1]+b[:X]*r,b[X:]])
    m=m[:N].copy();nv=np.sqrt(fftconvolve((m**2).mean(1),np.ones(SR*3)/(SR*3),'same').clip(1e-9));m=m/(nv/np.median(nv))[:,None]**.5;m*=.075/np.sqrt((m**2).mean());q=np.arange(N)/SR
    m*=(np.interp(q,*zip(*volumes))*np.minimum(1,q/.3)*np.minimum(1,(T-q)/.8))[:,None]
    n=int(2.4*SR);ir=np.stack([fl(rng.standard_normal(n),180,3800)*np.exp(-np.arange(n)/SR*2.7) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));rv=np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)
    e=np.sqrt(fftconvolve(vo**2,np.ones(11000)/11000,'same').clip(0));e=np.clip(e/.08,0,1);h=np.hanning(int(.3*SR));e=fftconvolve(e,h/h.sum(),'same')
    bd=m*(1-.55*e)[:,None]*.9+amb*(1-.5*e)[:,None]*.9+(np.tanh(fx*1.1)*.62+rv*.42)*(1-.5*e)[:,None];bd-=fl(bd,900,3500)*(.35*e)[:,None]
    o=np.tanh((bd+(vo+.045*fftconvolve(vo,ir[:,0])[:N])[:,None])*1.05);o*=.92/np.abs(o).max();z=int(.3*SR);o[-z:]*=np.linspace(1,0,z)[:,None]
    with wave.open(saida,'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype(np.int16).tobytes())
    p=e>.6;db=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);print('som: voz',round(db(vo[p])-db(bd[p]),1),'dB acima do fundo',flush=True)
