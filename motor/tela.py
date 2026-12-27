"""desenho: camera, luz, chuva, legenda e titulos em pixel"""
import cv2,numpy as np,math,random,os
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS=1080,1920,30;AQUI=os.path.dirname(os.path.abspath(__file__))
CL=(255,250,235);OR=(255,176,72);AZ=(128,186,255);AM=(255,220,120)
def ez(x):x=max(0,min(1,x));return x*x*(3-2*x)
def lp(t,a,b):return ez((t-a)/(b-a))
def carrega(f):
    a=cv2.imread(f,cv2.IMREAD_COLOR);assert a is not None,f'imagem nao abriu: {f}'
    k=max(W/a.shape[1],H/a.shape[0]);a=cv2.resize(a,(max(W,round(a.shape[1]*k)),max(H,round(a.shape[0]*k))),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    x=(a.shape[1]-W)//2;y=(a.shape[0]-H)//2;return a[y:y+H,x:x+W,::-1].copy()
def cam(fr,cx,cy,z,sx=0,sy=0):
    w,h=W/z,H/z;x=min(max(cx-w/2,0),W-w);y=min(max(cy-h/2,0),H-h)
    return cv2.warpAffine(fr,np.float32([[z,0,-x*z+sx],[0,z,-y*z+sy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def esc(fr,k):return cv2.convertScaleAbs(fr,alpha=float(k))
def cola(fr,a,x,y,k=1.):
    h,w=a.shape[:2];x,y=int(x),int(y);X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0:return
    s=a[Y0-y:Y1-y,X0-x:X1-x];m=cv2.merge([cv2.convertScaleAbs(s[...,3],alpha=k)]*3);d=fr[Y0:Y1,X0:X1]
    fr[Y0:Y1,X0:X1]=cv2.add(cv2.multiply(s[...,:3],m,scale=1/255),cv2.multiply(d,255-m,scale=1/255))
_f={}
def fonte(n,s):
    if (n,s) not in _f:_f[(n,s)]=ImageFont.truetype(f'{AQUI}/fontes/{n}.ttf',s,layout_engine=ImageFont.Layout.BASIC)
    return _f[(n,s)]
def glifo(w,n,s):
    "palavra em mascara de pixels; o Z e desenhado a mao porque o da fonte parece 2"
    f=fonte(n,s);im=Image.new('1',(int(f.getlength(w))+10,int(s*1.8)));d=ImageDraw.Draw(im);d.fontmode='1';x=1
    for ch in w:
        if ch=='Z' and n=='px700':
            b=f.getbbox('T');e=max(2,s//10);y0,y1=b[1]+4,b[3]+3;lw=round(s*.5)
            for q in range(y1-y0+1):X=x+lw-e-round((lw-e)*q/(y1-y0));d.rectangle((X,y0+q,X+e,y0+q),fill=1)
            d.rectangle((x,y0,x+lw,y0+e),fill=1);d.rectangle((x,y1-e,x+lw,y1),fill=1);x+=lw+e+1
        else:d.text((x,4),ch,fill=1,font=f);x+=f.getlength(ch)
    m=np.array(im);c=np.nonzero(m.any(0))[0];return m[:,:c.max()+1] if len(c) else m[:,:4]
def desloca(m,dx,dy):
    o=np.zeros_like(m);h,w=m.shape;o[max(0,dy):h+min(0,dy),max(0,dx):w+min(0,dx)]=m[max(0,-dy):h+min(0,-dy),max(0,-dx):w+min(0,-dx)];return o
def arte(ps,esp,k=4,ob=2):
    "junta palavras coloridas, com contorno escuro, e amplia k vezes"
    h=max(m.shape[0] for m,_ in ps)+4;w=sum(m.shape[1]+esp for m,_ in ps)+8;a=np.zeros((h,w,4),np.uint8);al=np.zeros((h,w),bool);x=4;pos=[]
    for m,c in ps:al[:m.shape[0],x:x+m.shape[1]]|=m;pos.append(x);x+=m.shape[1]+esp
    q=al.copy()
    for dx in range(-ob,ob+1):
        for dy in range(-ob,ob+2):q|=desloca(al,dx,dy)
    a[q]=(14,8,22,255)
    for (m,c),x in zip(ps,pos):a[:m.shape[0],x:x+m.shape[1]][m]=(*c,255)
    return cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_NEAREST)
_l={}
def linha(l,cores):
    if l not in _l:_l[l]=arte([(glifo(w,'px700',24),cores.get(w.strip('.,!?:;'),CL)) for w in l.split()],6)
    return _l[l]
def duas(t):
    f=fonte('px700',24)
    if f.getlength(t)<222 or ' ' not in t:return [t]
    w=t.split();b=min(range(1,len(w)),key=lambda i:max(f.getlength(' '.join(w[:i])),f.getlength(' '.join(w[i:]))));return [' '.join(w[:b]),' '.join(w[b:])]
def legenda(fr,caps,t,cores):
    for a,b,tx in caps:
        if a<=t<b:
            ls=duas(tx);y=1500-100*(len(ls)-1)-(10 if t-a<.07 else 0)
            for l in ls:s=linha(l,cores);cola(fr,s,(W-s.shape[1])//2,y);y+=100
_t={}
def titulo(fr,linhas,a):
    fr[:640]=(fr[:640]*(1-(.55*a)*np.linspace(1,0,640)[:,None,None])).astype(np.uint8);y=170
    for i,l in enumerate(linhas):
        tx,s=l[0],l[1];c={'laranja':OR,'azul':AZ,'amarelo':AM}.get(l[2] if len(l)>2 else '',CL if i==0 and len(linhas)>1 else AM)
        k=(tx,s,c)
        if k not in _t:
            g=arte([(glifo(w,'px700',s),c) for w in tx.split()],max(4,s//4),4,3);z=min(1,980/g.shape[1]);_t[k]=g if z==1 else cv2.resize(g,None,fx=z,fy=z,interpolation=cv2.INTER_AREA)
        g=_t[k];cola(fr,g,(W-g.shape[1])//2,y-int(20*(1-a)),a);y+=int(g.shape[0]*.8)
def cor(t,s=0):k=int(t*12)+s*31;return .88+.12*math.sin(k*1.7)+.07*math.sin(k*4.1)
class Fogo:
    "acha sozinho as chamas da arte (laranja e azul) e faz a luz delas pulsar e dancar"
    def __init__(s,im):
        r,g,b=[im[...,i].astype(int) for i in(0,1,2)];s.z=[]
        for m,c in(((r>235)&(g>120)&(g<235)&(b<110),(255,130,40)),((b>225)&(g>150)&(r<130),(50,130,255))):
            m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((13,13),np.uint8));n,lb,st,ce=cv2.connectedComponentsWithStats(m)
            for i in sorted(range(1,n),key=lambda i:-st[i,4])[:14]:
                x,y,w,h,a=st[i]
                if 500<a<60000 and h>w*.7 and y<1450:s.z.append((x,y,w,h,c))
        s.g={}
    def __call__(s,fr,t):
        src=fr.copy();q=int(t*12)/12
        for i,(x,y,w,h,c) in enumerate(s.z):
            m=int(w*.35)+6;x0,x1,y0,y1=max(0,x-m),min(W,x+w+m),max(0,y-m),min(H,y+h);Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32)
            u=np.clip((y1-Y)/(y1-y0),0,1);f=np.clip(1.5-1.5*np.abs(X-x-w/2)/(w/2+m),0,1);A=min(10,3+w*.05)
            fr[y0:y1,x0:x1]=cv2.remap(src,(X+A*np.sin(q*9+i+np.floor(u*6)*.9)*u*f).astype(np.float32),(Y+A*math.sin(q*13+i*2)*.7*u*f).astype(np.float32),cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
            brilho(fr,x+w/2,y+h/2,min(420,int(max(w,h)*1.7)),c,.30*cor(t,i))
_G={}
def brilho(fr,x,y,r,c,k):
    x,y,r=int(x),int(y),int(r)
    if r not in _G:q=max(8,r//4);Y,X=np.mgrid[-q:q,-q:q];g=np.clip(1-np.hypot(X,Y)/q,0,1)**2;_G[r]=cv2.resize((g*255).astype(np.uint8),(2*r,2*r))
    X0,Y0,X1,Y1=max(0,x-r),max(0,y-r),min(W,x+r),min(H,y+r)
    if X1<=X0 or Y1<=Y0 or k<=0:return
    g=_G[r][Y0-y+r:Y1-y+r,X0-x+r:X1-x+r];fr[Y0:Y1,X0:X1]=cv2.add(fr[Y0:Y1,X0:X1],cv2.merge([cv2.convertScaleAbs(g,alpha=k*v/255) for v in c]))
def chuva(fr,t,n=110):
    r=random.Random(5)
    for i in range(n):
        v=r.uniform(1300,1900);x=r.uniform(0,W+500);y=(r.uniform(0,H+200)+t*v)%(H+200)-100;l=r.choice([30,42,54]);k=r.uniform(.25,.6)
        for q in range(0,l,6):
            X=int((x-(y+q)*.25)//6*6);Y=int((y+q)//6*6)
            if 0<=X<W-6 and 0<=Y<H-6:fr[Y:Y+6,X:X+6]=cv2.addWeighted(fr[Y:Y+6,X:X+6],1-k,np.full((6,6,3),(170,195,255),np.uint8),k,0)
def particulas(fr,t,tipo,n=46):
    r=random.Random(9);c,vy=((255,150,60),-150) if tipo=='brasas' else ((225,235,255),110) if tipo=='neve' else ((200,190,230),-22)
    for i in range(n):
        s=r.choice([6,6,8,10]);v=r.uniform(.6,1.4)*vy;y=(r.uniform(0,H)+t*v)%H;x=(r.uniform(0,W)+26*math.sin(t*r.uniform(.6,1.8)+i))%W;k=r.uniform(.3,.9)*(.6+.4*math.sin(t*5+i))
        X,Y=int(x//2*2),int(y//2*2);p=fr[Y:Y+s,X:X+s]
        if p.size:p[:]=cv2.addWeighted(p,1-k,np.full(p.shape,c,np.uint8),k,0)
_n={}
def neblina(fr,t):
    if 'n' not in _n:
        g=np.random.default_rng(3).random((14,24)).astype(np.float32);g=np.hstack([g,g[:,:1]]);_n['n']=cv2.resize(np.hstack([g[:,:-1],g[:,:-1]]),(W*4,H//2),interpolation=cv2.INTER_CUBIC).clip(0,1)
    m=_n['n'];x=int(t*45)%(W*2);f=m[:,x:x+W]*np.linspace(0,1,H//2)[:,None]*.38;b=fr[H//2:];b[:]=(b*(1-f[...,None])+np.float32((120,115,165))*f[...,None]).astype(np.uint8)
