import sys,json,os,cv2,numpy as np,math,random,subprocess
sys.argv=[sys.argv[0]]+sys.argv[1:]
import v6,v3
from v6 import *
from com import ideia
sys.path.insert(0,'/home/claude/aldranor/motor')
import tela,voz as VZ
ART='/home/claude/aldranor/entrada/ep02/'
def A_(n):
    if ('a',n) not in S:S[('a',n)]=cv2.imread(f'{ART}{n:02d}.png')[...,::-1].copy()
    return S[('a',n)]
R_=json.load(open('/home/claude/aldranor/episodios/ep02/roteiro.json'))['cenas'];FA_={i:c['fala'] for i,c in enumerate(R_,1)}
TP=json.load(open('/home/claude/ep2m/voz/tempos.json')) if os.path.exists('/home/claude/ep2m/voz/tempos.json') else {str(k):dict(d=len(f)*.066,w=[(i*.36,i*.36+.3,w) for i,w in enumerate(f.split())]) for k,f in FA_.items()}
PRE={1:.25,2:.3,3:.3,4:.3,5:.3,6:.3,7:.4,8:.3,9:.35,10:.3,11:.5,12:1.9,13:.35};POS={1:.35,2:.35,3:.5,4:.5,5:.9,6:.5,7:.6,8:1.1,9:1.0,10:.5,11:1.3,12:1.0,13:1.3}
WT={k:[PRE[k]+x for x in VZ.casa(FA_[k],TP[str(k)]['w'])] for k in FA_};DU={k:round((PRE[k]+TP[str(k)]['d']+POS[k])*30)/30 for k in FA_}
def w(k,p,n=0):
    l=[i for i,x in enumerate(FA_[k].split()) if VZ.limpo(x)==VZ.limpo(p)];return WT[k][l[n]]
CAP={}
for k,f in FA_.items():
    q=VZ.quebra(f);CAP[k]=[(WT[k][a],WT[k][q[j+1][0]] if j+1<len(q) else PRE[k]+TP[str(k)]['d']+.3,tx) for j,(a,tx) in enumerate(q)]
O2,A2=(255,176,72),(128,186,255);CORES={**{x:O2 for x in('Aldrava','Íria','Bento','Ana')},**{x:A2 for x in('Norvão','Noro','Runa','Jonas')},**{x:(255,220,120) for x in('Aldranor','letra','seis','vazias','gente','estrada','nome','Ninguém','sim','Nenhum','grade','caiu','voltar','muro','barriga','sabia','batidas','pararam','escutando','ideia','melhores')}}
def recorta(n,polys,it=4):
    "separa personagem do fundo: devolve camada RGBA e fundo preenchido"
    f=f'/home/claude/ep2m/m_{n}.png';a=A_(n) if isinstance(n,int) else L_(n)
    if not os.path.exists(f):
        m=np.full((H,W),cv2.GC_BGD,np.uint8);p=np.zeros((H,W),np.uint8)
        for q in polys:cv2.fillPoly(p,[np.int32(q)],1)
        k=np.ones((9,9),np.uint8);m[cv2.dilate(p,k,iterations=5)>0]=cv2.GC_PR_BGD;m[p>0]=cv2.GC_PR_FGD;m[cv2.erode(p,k,iterations=6)>0]=cv2.GC_FGD
        cv2.grabCut(a[...,::-1].copy(),m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK);r=((m==1)|(m==3)).astype(np.uint8)
        r=cv2.morphologyEx(cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),cv2.MORPH_OPEN,np.ones((9,9),np.uint8));cv2.imwrite(f,r*255)
    r=cv2.imread(f,0);c=np.dstack([a,cv2.GaussianBlur(cv2.dilate(r,np.ones((5,5),np.uint8)),(3,3),0)])
    g=f'/home/claude/ep2m/f_{n}.png'
    if not os.path.exists(g):
        s=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);mm=cv2.dilate(cv2.resize(r,(W//4,H//4)),np.ones((7,7),np.uint8));b=cv2.resize(cv2.inpaint(s,(mm>0).astype(np.uint8)*255,5,cv2.INPAINT_TELEA),(W,H),interpolation=0);d=cv2.dilate(r,np.ones((17,17),np.uint8))[...,None]>0;cv2.imwrite(g,np.where(d,b,a)[...,::-1])
    return c,cv2.imread(g)[...,::-1].copy()
def CR(n,polys):
    if ('cr',n) not in S:S[('cr',n)]=recorta(n,polys)
    return S[('cr',n)]
def camada(b,c,dx=0,dy=0,z=1.,cx=540,cy=960,rot=0):
    M=cv2.getRotationMatrix2D((cx,cy),rot,z);M[:,2]+=(dx,dy);l=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_LINEAR);m=cv2.merge([l[...,3]]*3);return cv2.add(cv2.multiply(l[...,:3],m,scale=1/255),cv2.multiply(b,255-m,scale=1/255))
def pisca(b,ol,t,ts):
    "fecha os olhos por 4 quadros"
    if not any(q<=t<q+.13 for q in ts):return
    for x,y,rx,ry in ol:
        h=2*ry-6;c=b[y+ry:y+ry+h//2,x-rx:x+rx];b[y-ry+6:y+ry,x-rx:x+rx]=cv2.resize(c[::-1],(2*rx,h),interpolation=0);cv2.rectangle(b,(x-rx,y+ry-12),(x+rx,y+ry-3),(24,12,24),-1)
def tch(b,src,l,t,r=300,k=1.):
    for i,(x,y0,y1,hw,az) in enumerate(l):flama(b,src,x,y0,y1,hw,t,i*3,max(5,hw*.2));glow(b,x,(y0+y1)/2,r,(40,120,255) if az else (255,130,40),k*(.45*fl(t,i)-.08))
def pano(b,x0,y0,x1,y1,t,a=9,s=0):return deform(b,(x0,y0,x1,y1),lambda ux,uy:(a*np.sin(2.4*t+s+uy*4)*uy*np.clip(1-uy,0,.25)*4*np.sin(np.pi*ux)**.5,0*ux))
def fagulha(b,t,c=(255,170,80),n=26,vy=-60,sd=2):
    R=random.Random(sd)
    for i in range(n):
        x=(R.uniform(0,W)+30*math.sin(t*R.uniform(.5,1.6)+i))%W;y=(R.uniform(0,1500)+t*vy*R.uniform(.5,1.5))%1500;k=.35+.65*abs(math.sin(t*2+i));X,Y=int(x//6*6),int(y//6*6);p=b[Y:Y+6,X:X+6]
        if p.size:p[:]=np.uint8(p*(1-k*.8)+np.array(c)*k*.8)
def po(b,q,y,n=60,cor=(150,130,176)):
    R=random.Random(8)
    if 0<=q<1:
        for i in range(n):x=R.uniform(0,W);Y=y-R.uniform(10,260)*q**.5+500*q*q;px(b,x//6*6,Y//6*6,R.choice([6,12,18]),cor)
def sac(q,a=22,d=.45):return a*math.sin(q*70)*max(0,1-q/d) if q>=0 else 0
def placa(b,l,t,t0):
    a=lp(t,t0,t0+.15)
    if a>0:
        b[:620]=(b[:620]*(1-.55*a*np.linspace(1,0,620)[:,None,None])).astype(np.uint8)
        for g,y in l:cen(b,g,540,y-int(20*(1-a)),a)
# ---- cenas
P1=[[(0,0),(260,0),(290,150),(210,280),(330,560),(400,720),(560,960),(640,900),(660,680),(740,420),(860,260),(850,0),(1080,0),(1080,1500),(860,1500),(800,1050),(820,840),(690,1100),(560,1220),(420,1130),(250,860),(200,900),(360,1500),(0,1500)]]
def c1_(t):
    c,f=CR(1,P1);tl=w(1,'letra');b=f.copy();tch(b,f,[(400,470,520,22,0),(675,470,520,22,1)],t,150,.8);z=1.02+.045*t
    b=cam(b,540,470,z);ps=t*5.2;q=max(0,t-tl);v=1-lp(t,tl-.3,tl);b=camada(b,c,7*math.sin(ps/2)*v,-abs(math.sin(ps/2))*14*v+8,1.03,540,960,.5*math.sin(ps/2)*v)
    fagulha(b,t,(190,180,255),18,-14)
    if t>tl:
        # a letra racha a cena no meio
        g=int(34*(1-math.exp(-q*7)));o=np.zeros_like(b);o[:,:540-g]=b[:,g:540];o[:,540+g:]=b[:,540:W-g]
        k=lp(q,0,.25);o[:,:540]=cv2.transform(o[:,:540].copy(),np.float32([[1+.12*k,0,0],[0,1-.08*k,0],[0,0,1-.3*k]]));o[:,540:]=cv2.transform(o[:,540:].copy(),np.float32([[1-.35*k,0,0],[0,1-.12*k,0],[0,0,1+.1*k]]));b=np.ascontiguousarray(o)
        if q<.1:b=cv2.add(b,np.full_like(b,int(150*(1-q/.1))))
    return cam(b,540,900,1.05+.05*lp(t,0,tl),0,sac(t-tl,18))
def c2_n(t):
    s=A_(2);b=s.copy();b=pano(b,216,90,410,500,t);b=pano(b,636,90,826,500,t,9,1.7);tch(b,s,[(78,330,490,55,0),(1005,340,490,55,1)],t,420)
    b=respira(b,(0,900,480,1500),t,8,2.);b=respira(b,(565,880,1080,1500),t,8,1.8,1.5);b=deform(b,(60,880,190,1400),lambda ux,uy:(8*np.sin(t*2.1+uy*3)*uy*np.sin(np.pi*ux),0*ux))
    b=deform(b,(560,490,1000,860),lambda ux,uy:(5*np.sin(t*2.6+uy*5)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(ux<.55),0*ux))
    ti,tn=w(2,'Íria'),w(2,'Noro');di,dn=lp(t,ti-.12,ti+.08)-lp(t,tn-.12,tn+.05),lp(t,tn-.12,tn+.08);fi=lp(t,DU[2]-.45,DU[2]-.25)
    o=b.copy();o[:,:512]=esc(b[:,:512].copy(),1-.68*dn*(1-fi));o[:,512:]=esc(b[:,512:].copy(),1-.68*di)
    if t<ti-.1:
        a=1-lp(t,ti-.4,ti-.12);placa(o,[],t,0);cen(o,tt('EPISÓDIO','px700',34,CL,3),540,210,a);cen(o,tt('2','ps',56,(255,220,120),3),540,345-(20 if t<.12 else 0),a)
    z=1.3-.24*lp(t,0,ti-.2)+.3*di+.3*dn*(1-fi);fagulha(o,t);return cam(o,540-260*di+270*dn*(1-fi),760,z,sac(t-ti,8,.2)+sac(t-tn,8,.2))
JAN=[(212,455,120),(944,455,120),(378,733,60),(822,767,60),(455,767,56),(733,767,56)]
def gente6():
    if 'g6' not in S:
        q=cv2.cvtColor(cv2.imread('g/quatro.png',-1),cv2.COLOR_BGRA2RGBA);h,w_=q.shape[:2];o=[]
        def ap(a):
            a=a.copy();a[...,3]=np.where(a[...,3]>140,255,0);y,x=np.nonzero(a[...,3]);return a[y.min():y.max()+1,x.min():x.max()+1]
        I=cv2.cvtColor(cv2.imread('g/iria.png',-1),cv2.COLOR_BGRA2RGBA);N=cv2.cvtColor(cv2.imread('g/noro.png',-1),cv2.COLOR_BGRA2RGBA)
        for a,al in ((ap(q[:h//2,:w_//2]),300),(ap(q[h//2:,:w_//2]),290),(ap(I),370),(ap(N),370),(ap(q[h//2:,w_//2:]),290),(ap(q[:h//2,w_//2:]),300)):o.append(cv2.resize(a,(int(a.shape[1]*al/a.shape[0]),al),interpolation=cv2.INTER_AREA))
        S['g6']=o
    return S['g6']
def c3_n(t):
    s=A_(3);b=s.copy();b=deform(b,(50,630,190,930),lambda ux,uy:(16*np.sin(t*3.2+uy*5)*uy*np.sin(np.pi*ux),0*ux));b=deform(b,(940,550,1040,720),lambda ux,uy:(12*np.sin(t*3.6+uy*5)*uy*np.sin(np.pi*ux),0*ux))
    b=deform(b,(170,800,310,1190),lambda ux,uy:(14*math.sin(t*1.3)*ux*(1-ux)*2.4*np.sin(np.pi*uy)**.4,0*ux));b=deform(b,(490,1030,630,1140),lambda ux,uy:(0*ux,4*math.sin(t*2)*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
    tg,ts,tc=w(3,'guerra'),w(3,'seis'),w(3,'centenas');dk=.55*lp(t,tg,tg+1.4)
    for i,(x,y,r) in enumerate(JAN):
        k=1-lp(t,tg+.18*i,tg+.18*i+.12)
        if k>0:j=b[y-r//2:y+r//2,x-r//3:x+r//3];e=(j.max(2)<95)[...,None];j[:]=np.where(e,np.uint8(j*(1-k)+np.array((255,190,90))*k),j);glow(b,x,y,int(r*2.4),(255,160,60),.8*k*fl(t,i))
    b=esc(b,1.12-.35*dk);tela.neblina(b,t)
    if t>ts-.35:
        for i,(a,x) in enumerate(zip(gente6(),(130,290,440,640,790,950))):
            q=t-(ts-.35)-.11*i;k=lp(q,0,.12)
            if k>0:
                ou=lp(t,tc+.2,tc+.8);y=1330+(12 if i in(2,3) else 40);pu=int(70*math.sin(min(1,max(0,q)/.25)*math.pi));br=int(4*math.sin(t*2.4+i));im=cv2.resize(a,(a.shape[1],a.shape[0]+br),interpolation=0);som_(b,x,y,a.shape[1]*.9);cola(b,im,x-a.shape[1]/2,y-im.shape[0]-pu,k)
        b=np.ascontiguousarray(b)
    z=1.0+.35*lp(t,ts-.45,ts-.1)-.34*lp(t,tc,tc+1.2)
    return cam(b,540,700+420*lp(t,ts-.45,ts-.1)-260*lp(t,tc,tc+1.2),max(1.02,z)+.01*t)
def c4_n(t):
    b=v6.s33(t*5.4/DU[4]);tela.neblina(b,t+4);return b
def c5_n(t):
    s=A_(5);b=s.copy();tch(b,s,[(62,630,740,44,0),(1012,635,740,44,1)],t,300);b=pano(b,56,380,190,640,t,7);b=pano(b,900,380,1040,640,t,7,2)
    b=respira(b,(30,760,570,1440),t,8,2.);b=respira(b,(560,800,1060,1440),t,8,1.8,1.2);b=deform(b,(570,1000,720,1230),lambda ux,uy:(7*np.sin(t*2.3+uy*3)*uy*np.sin(np.pi*ux),0*ux))
    pisca(b,[(284,951,30,24),(376,947,30,24)],t,(1.2,4.4,6.6));pisca(b,[(737,976,22,28),(816,976,22,28)],t,(2.9,5.2,7.4))
    t1,t2,tp=w(5,'Runa'),w(5,'E'),w(5,'perguntavam');fagulha(b,t)
    if t<t1-.05:return cam(b,320,980,1.75+.07*t)
    if t<t2-.05:return cam(b,770,1010,1.75+.07*(t-t1))
    tq=w(5,'qual');z=1.0+.05*lp(t,t2,tq)+.42*ez((t-tq)/1.6)
    if t>tq:
        a=lp(t,tq,tq+.15);b[:760]=(b[:760]*(1-.5*a*np.linspace(1,0,760)[:,None,None])).astype(np.uint8)
    b=cam(b,540,960,1.02+.10*lp(t,t2,tq+1.5))
    if t>tq:cen(b,qual(),540,215-int(20*(1-a)),a);cen(b,tt('SEU NOME?','px700',42,(255,220,120),3),540,330-int(20*(1-a)),a)
    return b
CAM6=[(262,520),(250,560),(240,600),(270,655),(320,700),(385,765),(445,845),(500,935),(538,1040),(535,1210),(640,860),(710,775),(775,700),(820,640),(852,585),(828,530)]
def c6_n(t):
    tn=w(6,'Ninguém')-.1
    if t<tn:
        ta,tj=w(6,'letra'),w(6,'letra',2);q=np.interp(t,[0,ta,w(6,'Aldrava'),tj,w(6,'Norvão'),tn],[.35,.6,1.5,2.5,4.06,5.0]);return pessoas(t,q)
    q=t-tn;s=A_(6);b=s.copy()
    for i,(x,y) in enumerate(CAM6):
        r=int(np.interp(y,[500,1210],[26,82]));u=abs(math.sin(t*7+i*1.3))*np.interp(y,[500,1210],[3,11]);b=deform(b,(max(0,x-r),y-int(r*1.2),x+r,y+int(r*1.2)),lambda ux,uy:(0*ux,u*np.clip(np.minimum(uy,1-uy)*6,0,1)*np.clip(np.minimum(ux,1-ux)*6,0,1)))
    for x,y in ((198,425),(336,425)):glow(b,x,y,170,(255,130,40),.5*fl(t,x))
    for x,y in ((748,425),(876,425)):glow(b,x,y,170,(40,120,255),.6*fl(t,x))
    glow(b,575,1235,170,(255,160,60),.5*fl(t));fagulha(b,t);return cam(b,540,1180-330*ez(q/2.2),1.75-.68*ez(q/2.2),0,sac(q,10,.25))
def pessoas(t,q):
    s=L_('listas');b=s.copy();tocha2(b,s,t,.5);b[:700]=(b[:700]*np.linspace(.42,1,700)[:,None,None]).astype(np.uint8)
    for i,(n,z,im,t0) in enumerate(v6.FL):
        d=(t-t0*1.05)*270
        if 0<d<840:anda(b,viaj(im,.72),540+(d if z else -d),1410+(i//2%2)*26,n,AZ if z else OR,t,z+2*i,min(1,d/60))
    for tx,x,t0,y,f,z_,c in (('A - I',285,w(6,'letra')-.1,215,'ps',16,CL),('ALDRAVA',285,w(6,'Aldrava'),330,'px700',28,OR),('J - Z',795,w(6,'letra',2)-.1,215,'ps',16,CL),('NORVÃO',795,w(6,'Norvão'),330,'px700',28,AZ)):
        if t>t0:cen(b,tt(tx,f,z_,c),x,y-int(24*(1-lp(t,t0,t0+.12))))
    return b
P7=[[(110,900),(130,760),(240,680),(400,690),(480,800),(470,950),(420,980),(480,1180),(540,1260),(600,1130),(640,1000),(570,960),(590,920),(640,900),(640,820),(600,700),(700,630),(850,630),(940,730),(900,900),(960,930),(960,1060),(1000,1180),(1000,1440),(900,1500),(90,1500),(80,1300),(110,1050),(200,970)]]
def c7_n(t):
    c,f=CR(7,P7);b=f.copy();tch(b,f,[(80,680,775,38,0),(1000,680,780,38,1)],t,300);b=pano(b,60,410,196,700,t,7);b=pano(b,870,410,1020,700,t,7,2);glow(b,440,700,420,(255,140,70),.25+.04*math.sin(t*2))
    ta,tj=w(7,'Ana'),w(7,'Jonas');e=ez((t-.3)/1.9);b=cam(b,540,900,1.0+.05*e+.008*t)
    k=c.copy();q=k[...,:3].copy();q=respira(q,(90,950,500,1500),t,7,2.);q=respira(q,(560,950,1000,1500),t,7,1.8,1.);q=deform(q,(100,680,500,980),lambda ux,uy:(4*np.sin(t*2+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy),0*ux))
    pisca(q,[(265,860,24,32),(345,860,24,32)],t,(1.9,ta+.5,5.1));pisca(q,[(733,832,26,30),(816,832,26,30)],t,(2.6,tj+.55));k[...,:3]=q
    b=camada(b,k,5*math.sin(t*1.3),10+4*math.sin(t*1.9),1.05+.05*e+.018*t,540,1300)
    for n,x,y,cc,t0 in (('ANA',300,495,OR,ta),('JONAS',790,415,AZ,tj)):
        if t>t0:cen(b,tt(n,'px700',30,cc,2,3),x,y-int(20*(1-lp(t,t0,t0+.12))))
    fagulha(b,t);z0=1.9-.88*ez((t-.2)/2.2);return cam(b,540,1330-420*ez((t-.2)/2.2),z0)
def c8_n(t):
    s=A_(8);b=s.copy();tch(b,s,[(98,170,275,40,0),(980,175,275,40,1)],t,320);b=pano(b,160,410,300,700,t,9);b=pano(b,780,410,920,700,t,9,1.5)
    br=math.sin(t*3.4);b=deform(b,(310,1140,480,1300),lambda ux,uy:(0*ux,12*br*(1-ux)*np.clip(ux*5,0,1)*np.sin(np.pi*uy)));b=deform(b,(610,1140,780,1300),lambda ux,uy:(0*ux,12*br*ux*np.clip((1-ux)*5,0,1)*np.sin(np.pi*uy)));b=respira(b,(440,1010,640,1470),t,6,2.4)
    b=respira(b,(210,90,430,345),t,4,1.8);b=respira(b,(620,80,900,345),t,4,1.7,1);b=deform(b,(220,130,420,340),lambda ux,uy:(4*np.sin(t*3+uy*5)*np.sin(np.pi*ux)*np.sin(np.pi*uy),0*ux))
    ti,tr,tb,tn=w(8,'Bento'),w(8,'Runa'),w(8,'Bastava'),w(8,'Nenhum');fagulha(b,t,(255,190,220),22,-20)
    if t<ti-.05:return cam(b,540,1250-60*lp(t,0,2),1.95-.12*t)
    if t<tr-.05:return cam(b,330,215,2.75+.12*(t-ti))
    if t<tb-.05:return cam(b,790,215,2.75+.12*(t-tr))
    e=ez((t-tb)/2.0);k=lp(t,tn-.1,tn+.15);b=esc(b,1-.3*k);glow(b,540,1250,420,(150,110,255),.3*k);return cam(b,540,700,1.22-.2*e+.05*max(0,t-tn))
HB=(int(1080*0),);BAR=[(148,206),(344,402),(653,711),(868,936)]
P9E=[[(0,1030),(60,1010),(160,1040),(330,920),(400,895),(515,900),(515,925),(420,950),(500,1030),(480,1050),(430,1100),(380,1070),(300,1090),(180,1130),(150,1250),(0,1310)]]
P9D=[[(545,905),(620,840),(720,790),(880,750),(960,730),(1020,560),(1080,510),(1080,1080),(1010,1110),(980,860),(900,850),(800,890),(790,960),(740,1000),(680,1020),(650,960),(640,890),(560,915)]]
def nove():
    if 'n9' not in S:
        a=A_(9);ce,_=recorta('9e',P9E) if False else (None,None);r={}
        for n,P in (('e',P9E),('d',P9D)):
            f=f'/home/claude/ep2m/m9{n}.png'
            if not os.path.exists(f):
                m=np.full((H,W),cv2.GC_BGD,np.uint8);p=np.zeros((H,W),np.uint8);cv2.fillPoly(p,[np.int32(P[0])],1);k=np.ones((9,9),np.uint8);m[cv2.dilate(p,k,iterations=4)>0]=2;m[p>0]=3;m[cv2.erode(p,k,iterations=3)>0]=1
                cv2.grabCut(a[...,::-1].copy(),m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);q=((m==1)|(m==3)).astype(np.uint8);q=cv2.morphologyEx(cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),cv2.MORPH_OPEN,np.ones((7,7),np.uint8));cv2.imwrite(f,q*255)
            r[n]=cv2.dilate(cv2.imread(f,0),np.ones((7,7),np.uint8))
        mao=cv2.max(r['e'],r['d']);s=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);mm=cv2.dilate(cv2.resize(mao,(W//4,H//4)),np.ones((5,5),np.uint8));f=cv2.resize(cv2.inpaint(s,(mm>0).astype(np.uint8)*255,4,cv2.INPAINT_TELEA),(W,H),interpolation=0);f=np.where(cv2.dilate(mao,np.ones((13,13),np.uint8))[...,None]>0,f,a)
        # refaz as barras por tras das maos copiando o trecho limpo
        for x0,x1 in BAR:f[640:1330,x0:x1]=a[1180:1300,x0:x1].repeat(6,0)[:690] if False else np.tile(a[560:680,x0:x1] if x0!=148 else a[840:960,x0:x1],(6,1,1))[:690]
        S['n9']=(f,np.dstack([a,r['e']]),np.dstack([a,r['d']]))
    return S['n9']
def grd():
    if 'gd' not in S:
        f=nove()[0];m=np.zeros((H,W),np.uint8)
        for x0,x1 in BAR:m[:,x0:x1]=255
        cv2.fillPoly(m,[np.int32([(0,428),(1080,326),(1080,438),(0,524)])],255);S['gd']=(f,m)
    return S['gd']
def c9_n(t):
    tc=w(9,'caiu')
    if t<tc:
        s=L_('maos');b=s.copy();q=3*math.sin(t*26)*lp(t,.3,tc);b=deform(b,(0,330,1080,1330),lambda ux,uy:(q*np.sin(np.pi*ux)*np.sin(np.pi*uy),2*q*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
        if t>tc-.16:
            g,m=grd();dy=int(H*(tc-t)/.16*.8)
            if 0<=dy<H:u=m[dy:]>0;b[:H-dy][u]=g[dy:][u]
        return cam(b,540,900,1.12+.14*lp(t,0,tc))
    q=t-tc;f,e,d=nove();b=f.copy();tch(b,f,[(97,555,705,46,0),(822,480,630,46,1)],t,320);a=34*math.exp(-q*3)-26*lp(q,.5,2.4);v=3*math.sin(t*15)*max(0,1-q/2)
    b=camada(b,e,a,v);b=camada(b,d,-a,-v)
    if q<.1:b=cv2.add(b,np.full_like(b,int(170*(1-q/.1))))
    po(b,q,1380);return cam(b,540,880,1.14-.08*lp(q,0,2.4),0,sac(q,26))
def c10_n(t):
    s=A_(10);b=s.copy();tch(b,s,[(935,290,490,52,1)],t,360);g=.5+.5*math.sin(t*11);b=deform(b,(420,650,680,890),lambda ux,uy:(0*ux,-20*g*(uy-.35)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*1.6))
    b=deform(b,(180,260,760,560),lambda ux,uy:(6*np.sin(t*6+uy*5)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(uy<.7),0*ux));b=respira(b,(60,880,1020,1480),t,9,4.);pisca(b,[(465,603,32,28),(620,600,32,28)],t,(.9,3.2,4.9))
    for x,y in ((428,650),(672,650)):
        for j in range(3):
            u=(t*1.1+j/3+(x>500)*.17)%1;Y=y+int(300*u*u);
            if u<.93:cv2.rectangle(b,(x-6,Y//6*6),(x+6,Y//6*6+18),(205,225,255),-1)
    tb=w(10,'derrubar');tm=w(10,'muro');j=0
    for q in (.35,.95,1.55,tb,tb+.45,tm):j+=sac(t-q,15,.3)
    b=cam(b,545,650+130*lp(t,1.2,3),1.42-.36*lp(t,.8,3.0)+.16*lp(t,tb,tm+.3),j*.7,j);po(b,t-tm,900,46);return b
def c11_n(t):
    s=A_(11);b=s.copy();flama(b,s,118,90,280,66,t,1,13);glow(b,118,200,520,(255,130,40),.5*fl(t)-.1);b=deform(b,(170,160,740,640),lambda ux,uy:(5*np.sin(t*1.9+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*((ux<.35)|(ux>.85)),0*ux));b=respira(b,(60,600,740,1480),t,9,1.7)
    pisca(b,[(498,505,26,24),(592,514,22,24)],t,(1.0,2.7,5.0))
    u=(t-1.2)/1.6
    if 0<u<1:cv2.rectangle(b,(462,int(530+130*u*u)//6*6),(472,int(530+130*u*u)//6*6+18),(215,230,255),-1)
    tm,ts=w(11,'mão'),w(11,'sabia');e=ez((t-(tm-.7))/1.1);h=w(11,'barriga')
    for q0 in (h,h+.85,h+1.7,h+2.55):
        for dd,am in ((0,1),(.2,.6)):
            q=t-q0-dd
            if 0<=q<.45:glow(b,560,1080,300,(255,190,90),.55*am*(1-q/.45))
    o=lp(t,ts,ts+1);fagulha(b,t);return cam(b,530-20*e,430+640*e-330*o,1.75-.1*e-.55*o+.02*t)
def c12_n(t):
    s=A_(12);b=s.copy();kn=(.25,.75,1.25);tp=w(12,'pararam');te=w(12,'escutando');viv=1-lp(t,tp,tp+.12)
    R=random.Random(4);m=np.zeros((560,240,3),np.uint8)
    for i in range(46):
        v=R.uniform(700,1000);x=R.uniform(0,300);y=(R.uniform(0,640)+t*v)%640-40;cv2.line(m,(int(x),int(y)),(int(x-9),int(y+34)),(80,110,170),3)
    r=b[60:470,415:655];lu=r.max(2);k=((r[...,2]>95)&(r[...,0]<150))[...,None];b[60:470,415:655]=np.where(k,cv2.add(r,m[:410]),r)
    if te-.15<t<te-.03 or te+.03<t<te+.09:b=cv2.add(b,np.full_like(b,34))
    pl=sum(max(0,1-(t-q)/.45) for q in kn if t>=q);am=(.28+.08*math.sin(t*3))*viv+.6*pl
    for x,y,rr in ((560,1010,200),(520,1100,230),(530,1170,260),(490,1260,200)):glow(b,x,y,rr,(170,70,255),am*.75)
    b=esc(b,1.15-.35*(1-viv));fagulha(b,t,(190,150,255),22,-10 if viv<.5 else -40)
    for q in kn:po(b,t-q,1260,18,(120,104,150))
    k=lp(t,te,te+.25)-lp(t,te+.5,te+.9);glow(b,525,1130,330,(190,90,255),.9*k)
    z=1.05+.75*ez((t-1.6)/(DU[12]-2.2));return cam(b,530,820+300*ez((t-1.4)/2.4),z,0,tremor(t,kn,18))
def c13_n(t):
    s=A_(13);b=s.copy();tch(b,s,[(255,835,915,26,0),(826,835,915,26,1)],t,280);b=pano(b,214,640,300,840,t,6);b=pano(b,768,640,860,840,t,6,1.5);b=respira(b,(60,1030,170,1230),t,5,2.);b=respira(b,(900,1020,1010,1230),t,5,2.1,1);glow(b,565,185,300,(110,120,255),.22+.05*math.sin(t*1.5))
    b=deform(b,(0,60,1080,430),lambda ux,uy:(14*np.sin(t*.5+uy*6)*np.sin(np.pi*uy)*np.clip((np.hypot(ux*1080-565,uy*370-125)-90)/60,0,1),0*ux));tj,tc=w(13,'Jonas'),w(13,'Comenta');fagulha(b,t,(200,190,255),18,-14)
    for q in (tj+.1,tj+.5):
        if 0<=t-q<.3:b=cam(b,540,960,1.004,0,sac(t-q,8,.25))
    if t<tc-.1:b=cam(b,820,1000,2.05-.1*t)
    else:q=t-tc+.1;b=cam(b,540,900,1.2-.17*ez(q/2.5));b=ideia(b,t,tc)
    f=DU[13]-t;return esc(b,max(0,f/.35)) if f<.35 else b
CE={1:c1_,2:c2_n,3:c3_n,4:c4_n,5:c5_n,6:c6_n,7:c7_n,8:c8_n,9:c9_n,10:c10_n,11:c11_n,12:c12_n,13:c13_n}
def quadro(k,t):
    fr=np.ascontiguousarray(CE[k](t)).copy()
    if k==12 and t<.3:fr=esc(fr,t/.3)
    if k==11 and DU[11]-t<.35:fr=esc(fr,max(0,(DU[11]-t)/.35))
    tela.legenda(fr,CAP[k],t,CORES);return fr
if __name__=='__main__':
    if sys.argv[1]=='foto':
        L=[a.split(':') for a in sys.argv[3:]];r=[cv2.resize(quadro(int(k),float(t) if float(t)>=0 else DU[int(k)]+float(t)),(324,576),interpolation=3) for k,t in L];n=6
        while len(r)%n:r.append(np.zeros_like(r[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)])[...,::-1])
    elif sys.argv[1]=='dur':print(DU,sum(DU.values()))
    else:
        for k in map(int,sys.argv[1:]):
            o=f'ep2m/c{k:02d}.mp4';p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
            for i in range(round(DU[k]*30)):p.stdin.write(quadro(k,i/30).tobytes())
            p.stdin.close();assert p.wait()==0;os.replace(o+'.tmp.mp4',o);print(k,DU[k],flush=True)
