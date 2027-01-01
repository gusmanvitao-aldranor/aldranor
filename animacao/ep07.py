"""Aldranor, episodio 7: A mentira. Animado cena por cena pelo Claude."""
import sys;_arg=sys.argv[:];sys.argv=['x']
from ferr import *
sys.argv=_arg;EP='/home/claude/ep7m/';usa(EP,'/home/claude/aldranor/entrada/ep07/')
R_=json.load(open('/home/claude/aldranor/episodios/ep07/roteiro.json'))['cenas'];FA_={i:c['fala'] for i,c in enumerate(R_,1)}
def chute(f):
    "tempo provisorio, so para desenhar antes de a narracao chegar"
    l=[];x=0
    for p in f.split():d=.16+.045*len(p);l.append((x,x+d,p));x+=d+(.35 if p[-1] in '.?!:' else .15 if p[-1]==',' else 0)
    return dict(d=x,w=l)
TP=json.load(open(EP+'voz/tempos.json')) if os.path.exists(EP+'voz/tempos.json') else {str(k):chute(f) for k,f in FA_.items()}
PRE={1:.35,2:.35,3:.35,4:.35,5:.35,6:.35,7:.4,8:.4,9:.6,10:.45,11:.45,12:.5,13:.4};POS={1:1.0,2:.8,3:.9,4:1.2,5:1.0,6:1.5,7:1.0,8:1.2,9:2.4,10:1.4,11:1.1,12:1.8,13:1.7}
WT={k:[PRE[k]+x for x in VZ.casa(FA_[k],TP[str(k)]['w'])] for k in FA_};DU={k:round((PRE[k]+TP[str(k)]['d']+POS[k])*30)/30 for k in FA_}
def w(k,p,n=0):
    l=[i for i,x in enumerate(FA_[k].split()) if VZ.limpo(x)==VZ.limpo(p)];return WT[k][l[n]]
CAP={}
for k,f in FA_.items():
    q=VZ.quebra(f);CAP[k]=[(WT[k][a],WT[k][q[j+1][0]] if j+1<len(q) else PRE[k]+TP[str(k)]['d']+.3,tx) for j,(a,tx) in enumerate(q)]
O2,A2,Y2,X2=(255,176,72),(128,186,255),(255,220,120),(214,150,255)
CORES={**{x:A2 for x in('Tito','Noro','neve','vento','gelou','Ninguém')},**{x:X2 for x in('voz','trono','três','pai','você','riu','embaixo')},**{x:Y2 for x in('pergunta','mentira','correu','presa','proibiu','prometeu','voltou','amigo','nome','eu','estou','aqui','dedos','rei','morreu','vela','verdade','viajando','volta','acendeu','sozinha','melhores')}}
def outra(ep,n):
    if ('ot',ep,n) not in S:S[('ot',ep,n)]=cv2.imread(f'/home/claude/aldranor/entrada/{ep}/{n:02d}.png')[...,::-1].copy()
    return S[('ot',ep,n)]
def mp(*ps):
    m=np.zeros((H,W),np.uint8)
    for p in ps:cv2.fillPoly(m,[np.int32(p)],255)
    return m
POL={
'braco2':(2,[[(28,478),(45,480),(130,510),(185,505),(230,530),(300,640),(262,690),(215,640),(150,620),(130,570),(70,570),(50,540),(70,515),(35,505)]]),
'mao3':(3,[[(425,720),(430,650),(455,640),(490,680),(500,780),(520,780),(520,840),(560,870),(610,865),(660,880),(720,890),(735,900),(725,1040),(690,1080),(620,1075),(540,1045),(520,1010),(450,925),(425,870)]]),
'tito4':(4,[[(455,470),(470,400),(520,365),(590,372),(635,420),(640,470),(612,500),(606,530),(615,575),(622,690),(625,740),(650,810),(665,850),(640,880),(655,905),(685,885),(715,885),(725,945),(700,952),(640,945),(620,900),(600,900),(580,1000),(575,1070),(555,1100),(535,1270),(470,1275),(465,1190),(430,1190),(425,1100),(380,1100),(330,1110),(310,1150),(270,1140),(215,1080),(220,1040),(160,1030),(135,960),(160,880),(230,840),(300,740),(330,640),(380,560),(430,515),(470,505)]]),
'braco5':(5,[[(325,1125),(400,1085),(425,1110),(470,1195),(510,1220),(550,1205),(583,1245),(572,1305),(530,1318),(450,1310),(425,1260)]]),
'punho7':(7,[[(0,0),(200,0),(300,240),(370,350),(360,420),(390,465),(500,450),(560,420),(610,440),(640,465),(720,470),(745,530),(800,620),(780,655),(760,650),(760,740),(720,765),(712,830),(680,860),(650,865),(645,920),(600,945),(565,945),(560,985),(510,1000),(350,985),(290,920),(200,800),(130,720),(40,610),(0,560)]]),
'ap8':(8,[[(160,1300),(250,1230),(315,1200),(345,1130),(400,1085),(520,1040),(552,1045),(556,1065),(530,1085),(450,1110),(490,1140),(505,1180),(490,1210),(445,1240),(410,1250),(370,1270),(310,1330),(225,1390),(180,1385)]]),
'tito12':(12,[[(705,520),(740,460),(790,442),(890,460),(930,520),(940,570),(920,620),(965,650),(970,750),(1079,920),(1079,950),(1000,930),(1060,995),(950,1000),(900,990),(700,1010),(650,1030),(570,1050),(490,1040),(500,1010),(570,985),(520,975),(420,968),(430,945),(520,935),(550,830),(570,770),(640,640),(740,610)]]),
}
def CT(n):return corta(n,*POL[n])
def tri(v,n):v=np.asarray(v)%(2*n);return np.where(v<n,v,2*n-1-v)
def grao(mask,f,g):
    k=cv2.GaussianBlur(mask.astype(np.float32),(0,0),4)[...,None];return (g*(1-k)+f*k).astype(np.uint8)
YY,XX=np.arange(H)[:,None].repeat(W,1),np.arange(W)[None,:].repeat(H,0)
def larga(n,k=21):return cv2.dilate(CT(n)[1],np.ones((k,k),np.uint8))>0
def bate(t,ts,d=.42):return sum(max(0,1-(t-q)/d)**1.6 for q in ts if t>=q)
def trem(t,ts,v=5):return sum(math.exp(-(t-k)*v) for k in ts if t>=k)
def fecha(b,box,a):return b if abs(a)<.5 else deform(b,box,lambda ux,uy:(0*ux,(uy-.5)*a*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
def fala(t,p0,p1,s=0):
    if not p0<=t<p1:return 0
    q=int(t*15)/15;return .35+.65*abs(math.sin(q*11+s))
def jan(ux,uy):return np.sin(np.pi*np.clip(ux,0,1))*np.sin(np.pi*np.clip(uy,0,1))
def vento(b,box,t,a=8,s=0,f=2.2):return deform(b,box,lambda ux,uy:(a*np.sin(t*f+s+uy*4-ux*2)*jan(ux,uy),a*.5*np.sin(t*f*.8+s+ux*4)*jan(ux,uy)))
def fogo(b,box,t,a=9,s=0,inc=0):
    "chama desenhada balancando; a base fica parada"
    q=int(t*15)/15;return deform(b,box,lambda ux,uy:((a*np.sin(q*11+s+uy*6)+inc)*(1-uy)*jan(ux,uy)*1.6,a*.8*math.sin(q*14+s*2)*(1-uy)*jan(ux,uy)*1.4))
def lagrima(b,p0,p1,q,s=12):
    if not 0<q<1:return
    u=q**1.6;x=int((p0[0]+(p1[0]-p0[0])*u)//4*4);y=int((p0[1]+(p1[1]-p0[1])*u)//4*4)
    cv2.rectangle(b,(x-s//2-3,y-s//2-3),(x+s//2+3,y+s+3),(150,120,190),-1);cv2.rectangle(b,(x-s//2,y-s//2),(x+s//2,y+s),(214,226,255),-1);cv2.rectangle(b,(x-s//4,y-s//4),(x,y),(255,255,255),-1)
def som_chao(b,x,y,rx,ry,k=.55):
    x0,x1,y0,y1=max(0,int(x-rx)),min(W,int(x+rx)),max(0,int(y-ry)),min(H,int(y+ry))
    if x1<=x0 or y1<=y0:return
    Y,X=np.mgrid[y0:y1,x0:x1];m=(np.clip(1.2-np.hypot((X-x)/rx,(Y-y)/ry),0,.6)/.6*k)[...,None];b[y0:y1,x0:x1]=(b[y0:y1,x0:x1]*(1-m)).astype(np.uint8)
def rach(n,box):
    if ('rc',n) not in S:
        p=A3(n).astype(np.float32);m=np.clip((np.minimum(p[...,0]+20,p[...,2])-p[...,1]-45)/110,0,1);m=np.maximum(m,(p.min(2)>150)*1.);o=np.zeros((H,W),np.float32);x0,y0,x1,y1=box;o[y0:y1,x0:x1]=m[y0:y1,x0:x1]
        v=np.ones((H,W),np.float32) # some aos poucos na borda da caixa
        if x0>0:v*=np.clip((XX-x0)/50.,0,1)
        if x1<W:v*=np.clip((x1-XX)/50.,0,1)
        v*=np.clip((YY-y0)/40.,0,1)*np.clip((y1-YY)/40.,0,1);S[('rc',n)]=((cv2.GaussianBlur(o,(0,0),7)*v)[...,None].astype(np.float32),box)
    return S[('rc',n)]
def pulsa(b,n,k,box=None,faixa=None):
    "k menor que 0 apaga a luz da rachadura, maior que 0 acende; faixa(y) limita por altura"
    m,(x0,y0,x1,y1)=rach(n,box);p=b[y0:y1,x0:x1];q=m[y0:y1,x0:x1];k=np.float32(k) if faixa is None else np.float32(faixa(np.arange(y0,y1)))[:,None,None]
    kn,kp=np.minimum(k,0),np.maximum(k,0);p[:]=np.clip(p*(1+(np.float32((.78,1.75,.48))*kn+kp*.25)*q).clip(0)+q*kp*np.float32((95,45,120)),0,255).astype(np.uint8)
def subir(b,x,y,larg,t,n=26,alt=420,c=(214,140,255),sd=4,k=1.):
    R=random.Random(sd)
    for i in range(n):
        u=(t*R.uniform(.35,.8)+i/n)%1;a,s=R.uniform(-larg,larg),R.choice([6,8,10])
        if R.random()<k:px(b,(x+a+30*u*math.sin(i+t*2))//6*6,(y-alt*u)//6*6,s,tuple(int(v*(1-.55*u)) for v in c))
def poeira(b,t,n=34,c=(190,170,240),sd=3):
    R=random.Random(sd)
    for i in range(n):
        x=(R.uniform(0,W)+22*math.sin(t*R.uniform(.4,1.1)+i))%W;y=(R.uniform(0,1450)-t*R.uniform(8,30))%1450;k=.15+.5*abs(math.sin(t*1.3+i));s=R.choice([5,6,8]);X,Y=int(x//2*2),int(y//2*2);p=b[Y:Y+s,X:X+s]
        if p.size:p[:]=np.uint8(p*(1-k)+np.array(c)*k)
def janneve(b,n,t,box):
    if ('mj',n) not in S:
        a=A3(n).astype(int);x0,y0,x1,y1=box;r=a[y0:y1,x0:x1];m=((r[...,2]-r[...,0]>38)&(r[...,2]>70)&(r[...,1]<190)).astype(np.uint8);m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),cv2.MORPH_OPEN,np.ones((13,13),np.uint8));S[('mj',n)]=(m>0,box)
    m,(x0,y0,x1,y1)=S[('mj',n)];r=b[y0:y1,x0:x1];c=r.copy();R=random.Random(n);h,ww=c.shape[:2]
    for i in range(44):
        v=R.uniform(60,150);x=int((R.uniform(0,ww)-t*v*.35)%ww)//5*5;y=int((R.uniform(0,h)+t*v)%h)//5*5;s=R.choice([5,5,8]);c[y:y+s,x:x+s]=(205,222,255)
    r[m]=c[m]
def pano2(b,x0,y0,x1,y1,t,a=8,s=0):return deform(b,(x0,y0,x1,y1),lambda ux,uy:(a*np.sin(2.1*t+s+uy*4)*uy*np.clip(1-uy,0,.25)*4*np.sin(np.pi*ux)**.5,0*ux))
def fumaca(b,x,y,t,k=1.,alt=230,n=2,s=15):
    z=b.copy()
    for j in range(n):
        for i in range(26):
            u=(i/26+t*.16)%1;X=x+(j-(n-1)/2)*46+(10+34*u)*math.sin(u*6+t*2.2+j*.7);Y=y-alt*u;r=int(s*(.6+.9*math.sin(math.pi*u)));cv2.rectangle(z,(int(X)//5*5-r//2,int(Y)//5*5-r//2),(int(X)//5*5+r//2,int(Y)//5*5+r//2),(236,214,235),-1)
    cv2.addWeighted(z,.42*k,b,1-.42*k,0,b)
def raios(b,t,k,cx,cy,y1=1100):
    if k<=0:return
    if ('ra',cx) not in S:
        Y,X=np.mgrid[0:y1:8,0:W:8].astype(np.float32);X-=cx;Y-=cy;S[('ra',cx)]=(np.arctan2(X,-Y),np.clip(1-np.hypot(X,Y)/1250,0,1)*np.clip(np.hypot(X,Y)/330-.3,0,1)*np.clip(-Y/200,0,1))
    an,fa=S[('ra',cx)];g=np.zeros_like(an)
    for i,(f,v) in enumerate(((7,.5),(11,-.7),(17,.35))):g+=np.clip(np.sin(an*f+t*v*2+i),0,1)**5
    g=cv2.resize((np.clip(np.clip(g,0,1)*fa*k,0,1)*255).astype(np.uint8),(W,y1),interpolation=0);b[:y1]=cv2.add(b[:y1],cv2.merge([cv2.convertScaleAbs(g,alpha=v) for v in (.55,.20,.78)]))
def onda(b,x,y,q,r=420,ach=.36,c=(214,140,255),n=46,s=10,per=.8):
    "anel de poeira que corre pelo chao a partir de uma batida"
    u=q/per
    if not 0<=u<1:return
    R=random.Random(int(x))
    for i in range(n):
        a=6.283*i/n+R.uniform(-.05,.05);d=r*(.20+.80*(1-(1-u)**2))*R.uniform(.92,1.07);px(b,(x+d*math.cos(a))//5*5,(y+d*ach*math.sin(a)-26*math.sin(math.pi*u)*R.random())//5*5,max(4,int(s*(1.2-u))),tuple(int(v*(1-.6*u)) for v in c))
def pedrinhas(b,pre,ps,alt,sombra=True,luz=1.):
    for i,p in enumerate(ps):
        dy,rot=alt(i);sombra and som_chao(b,p[0],p[1]+p[2]*.8,p[2]*1.2,p[2]*.35,.5*max(0,1-abs(dy)/220));c=CT(f'{pre}{i}')[0];X0,Y0,q=p[0]-90,p[1]-90,c[p[1]-90:p[1]+90,max(0,p[0]-90):p[0]+90].copy();q[...,:3]=esc(q[...,:3].copy(),luz);h_,w_=q.shape[:2];M=cv2.getRotationMatrix2D((w_/2,h_/2),rot,1);cola(b,cv2.warpAffine(q,M,(w_,h_),flags=0),max(0,X0),Y0+dy)
    return b
# ---- desenhos pequenos feitos em pixel
def contorno(c,m,cor=(18,8,30)):
    o=cv2.dilate(m,np.ones((3,3),np.uint8));r=np.zeros((*m.shape,4),np.uint8);r[o>0]=(*cor,255);r[m>0,:3]=c[m>0];return r
def poe(b,s,x,y,z,k=1.):s=cv2.resize(s,None,fx=z,fy=z,interpolation=0);cola(b,s,x-s.shape[1]/2,y-s.shape[0]/2,k)
def balao(b,x,y,im,t,t0,t1,cor,lado):
    if not t0<t<t1:return
    q=t-t0;z=(1.14 if q<.07 else 1)*(1-lp(t,t1-.1,t1));l=int(160*z);y=int(y+5*math.sin(t*4))
    if l<20:return
    for d,c in ((13,(16,8,28)),(7,cor)):
        cv2.rectangle(b,(x-l-d+14,y-l-d),(x+l+d-14,y+l+d),c,-1);cv2.rectangle(b,(x-l-d,y-l-d+14),(x+l+d,y+l+d-14),c,-1)
        for i in range(3):
            if lado:cv2.rectangle(b,(x+lado*(50+i*16)-20+i*4-d//2,y+l+i*15-2),(x+lado*(50+i*16)+20-i*4+d//2,y+l+i*15+15+d//2),c,-1)
    m=2*l-14;b[y-m//2:y-m//2+m,x-m//2:x-m//2+m]=cv2.resize(im,(m,m),interpolation=0)
def chamag(b,x,y,h,l,t,sd=0,e=8,k=1.):
    "chama grande de vela em pixels; l e a inclinacao (0 em pe, 1 deitada para a direita)"
    q=int(t*15)/15;n=34;Hh,Ww=int(h*1.5/e)+8,int(h*3.6/e)+10;c=np.zeros((Hh,Ww,3),np.uint8);bx,by=Ww/2-l*h*.8/e,Hh-5;hh=h*(1+.07*math.sin(q*17+sd))*(.74+.26*min(1,l*1.6))/e;M=[]
    for i in range(n):
        u=i/(n-1);X=bx+l*hh*1.5*u**1.2+(2.6*math.sin(q*12+sd+u*4))*u*(1-abs(l)*.5);Y=by-hh*(math.sin(min(1,u*1.25)*math.pi/2)*(1-.42*abs(l))-abs(l)*.30*max(0,u-.55)*2-(1-abs(l))*0)-(1-abs(l))*hh*.25*u-abs(l)*1.2*math.sin(u*4-q*16);r=hh*(.155+.085*max(0,1-l*1.6))*(min(1,.60+u*1.9))*(1-u)**(.62+.25*max(0,1-l*1.6));M.append((X,Y,r))
    for g,cc,d,lim in ((1.,(255,132,0),1.1,1),(.98,(255,190,20),0,.86),(.55,(255,244,170),0,.60)):
        for i,(X,Y,r) in enumerate(M):
            if i<=n*lim:cv2.circle(c,(int(round(X)),int(round(Y))),max(0,int(round(r*g+d))),cc,-1)
    m=(c.max(2)>0).astype(np.uint8)*255;o=cv2.resize(np.dstack([c,m]),None,fx=e,fy=e,interpolation=0);glow(b,x+l*h*.6,y-h*.45,int(h*2.0),(255,150,50),.50*k*fl(t,sd));cola(b,o,x-bx*e,y-by*e)
def FU(nm,n,qs,poly=(),esp=9):
    return limpo_(nm,n,[CT(q)[1] for q in qs]+[mp(p) for p in poly] if ('lp',nm) not in S else [],esp)
def guarda(f):
    def g():
        k='bg_'+f.__name__
        if k not in S:S[k]=np.ascontiguousarray(f())
        return S[k]
    return g
def pele(n,x,y,r=5):return tuple(int(v) for v in np.median(A3(n)[y-r:y+r,x-r:x+r].reshape(-1,3),0))
def semchama(a,x0,y0,x1,y1,lim=0):
    "apaga uma chama desenhada: tudo que e quente e claro dentro da caixa"
    p=a[y0:y1,x0:x1].astype(int);m=np.zeros((H,W),np.uint8);m[y0:y1,x0:x1]=((p[...,0]>115+lim)&(p[...,0]-p[...,2]>50))*255;return preenche(a,cv2.dilate(m,np.ones((13,13),np.uint8)),5)
# ---- fundos refeitos
@guarda
def f1():return semchama(A3(1),95,1130,225,1248)
@guarda
def f2():return FU('2',2,['braco2'],[[(508,545),(530,505),(580,500),(580,545),(535,562)]],5)
@guarda
def f3():
    f=FU('3',3,['mao3']).copy();a=A3(3);m=larga('mao3',23);g=np.where((YY<697)[...,None],a[YY,535+tri(XX-535,70)],a[YY,350+tri(XX-350,62)]);m|=mp([(420,636),(500,636),(510,740),(420,740)])>0;f=grao(m&(XX<700)&(YY<1085),g,f);return grao(m&(XX>=702),a,f)
@guarda
def f4():
    a=A3(4);m=larga('tito4',23)|(mp([(650,800),(740,800),(740,960),(600,960)],[(600,492),(645,490),(645,548),(600,552)])>0);f=FU('4',4,['tito4']).copy()
    ix=1444-XX;g=a[YY,np.clip(np.where(ix>990,990-tri(ix-990,45),ix),0,W-1)];f=grao(m&(XX>=366)&(YY<800),g,f)                       # porta e coluna: espelho do lado direito
    g=a[YY,60+tri(XX-60,90)];f=grao(m&(XX<366)&(YY<800),g,f)
    g=a[YY,810+tri(XX-810,150)];f=grao(m&(YY>=796)&(YY<1120),g,f);g=a[YY,60+tri(XX-60,130)];f=grao(m&(YY>=1120),g,f);f=grao(m&(YY>=1110)&(YY<1275)&(XX>400),a[YY,np.clip(1290-XX,0,W-1)],f)
    q=mp([(290,1480),(330,1455),(410,1455),(400,1510),(350,1560),(295,1555)],[(415,1400),(500,1385),(525,1395),(510,1440),(460,1470),(420,1465)],[(385,1350),(410,1325),(470,1325),(460,1370),(410,1390),(385,1380)],[(480,1290),(540,1275),(545,1300),(510,1325),(478,1320)])>0
    S['pg4']=cv2.GaussianBlur(cv2.dilate(q.astype(np.uint8),np.ones((9,9),np.uint8)).astype(np.float32),(0,0),4)[...,None];S['pg4a']=a
    g=a[YY,60+tri(XX-60,130)];f=grao(cv2.dilate(q.astype(np.uint8),np.ones((35,35),np.uint8))>0,g,f);return f
AN5=((540,1305,172,40),(540,1308,290,72),(540,1318,452,118))
def aneis(n,lst,prot,y0,esp=26.):
    "mascaras dos aneis de poeira, menos a rachadura"
    d=[]
    for cx,cy,rx,ry in lst:
        r=np.hypot((XX-cx)/rx,(YY-cy)/ry);gr=np.hypot((XX-cx)/rx**2,(YY-cy)/ry**2)/np.maximum(r,.01);e=np.abs(r-1)/np.maximum(gr,1e-4) # distancia em pontos
        d.append(cv2.GaussianBlur((np.clip(1.6-e/esp,0,1)*(prot==0)*(YY>y0)).astype(np.float32),(0,0),5)[...,None])
    return d
def piso(a,seed=5,esc_=6,med=39):
    s=cv2.resize(cv2.GaussianBlur(cv2.medianBlur(cv2.resize(a,(W//esc_,H//esc_),interpolation=cv2.INTER_AREA),med),(0,0),3),(W,H),interpolation=cv2.INTER_LINEAR);no=cv2.resize(np.float32(np.random.default_rng(seed).normal(0,1,(H//esc_,W//esc_))),(W,H),interpolation=0)[...,None];return np.clip(s*(1+.10*no),0,255).astype(np.uint8)
RA5=[(615,815),(650,870),(660,920),(675,945),(655,1000),(670,1050),(625,1100),(630,1135),(580,1190),(585,1240),(565,1290),(535,1340),(540,1370),(490,1410),(485,1450),(455,1500)]
def linha_(n,pts,e=15,nu=7):
    "troca a mascara automatica da rachadura por uma desenhada, sem pegar os aneis de poeira"
    z=np.zeros((H,W),np.uint8);cv2.polylines(z,[np.int32(pts)],False,255,e);S[('rc',n)]=((cv2.GaussianBlur(z.astype(np.float32)/255,(0,0),nu))[...,None],(0,min(p[1] for p in pts)-40,W,1560))
def anel(b,d,k,c=(226,112,240),sd=1):
    "anel de poeira pontilhado, no mesmo desenho da arte"
    if k<=.02:return b
    if ('gr',sd) not in S:S[('gr',sd)]=(cv2.resize(np.float32(np.random.default_rng(sd).random((H//6,W//6))),(W,H),interpolation=0))[...,None]
    y=np.nonzero(d.max((1,2))>0)[0];y0,y1=y[0],y[-1]+1;q=d[y0:y1]*np.clip(d[y0:y1]*1.5-S[('gr',sd)][y0:y1]*.9+.1,0,1)*min(1,k);b[y0:y1]=(b[y0:y1]*(1-q)+np.float32(c)*q).astype(np.uint8);return b
@guarda
def f5():
    f=FU('5',5,['braco5']).copy();pr=np.zeros((H,W),np.uint8);cv2.polylines(pr,[np.int32(RA5)],False,1,30);P=(piso(f)*np.float32((.55,.6,.72))).astype(np.uint8);S['d5']=aneis(5,AN5,pr,1185,13.);f=semchama(f,925,980,1030,1078).copy()
    joe=cv2.GaussianBlur(mp([(0,1100),(120,1120),(275,1170),(280,1270),(235,1322),(0,1322)]).astype(np.float32)/255,(0,0),3)[...,None]
    for d in aneis(5,AN5,pr,1185,40.):f=(f*(1-d*(1-joe))+P*d*(1-joe)).astype(np.uint8)
    S['d5']=[d*(1-joe) for d in S['d5']]
    m=larga('braco5',19)&(YY>1130);g=f[YY,690+tri(XX-690,110)];f=grao(m,g,f);z=f.copy();cv2.polylines(z,[np.int32(RA5)],False,(190,80,235),14);cv2.polylines(z,[np.int32(RA5)],False,(240,170,255),6);f=grao(m&(pr>0),z,f);linha_(5,RA5);return f
AN7=((465,960,300,76),(530,965,480,135))
RA7=[(905,215),(920,250),(860,310),(915,380),(895,430),(922,480),(870,550),(912,640),(820,750),(832,800),(750,910),(765,950),(710,1010),(680,1080),(693,1130),(620,1210),(615,1280),(575,1340),(535,1400)]
@guarda
def f7():
    a=A3(7);f=FU('7',7,['punho7']).copy();pr=np.zeros((H,W),np.uint8);cv2.polylines(pr,[np.int32(RA7)],False,1,40)
    q=np.random.default_rng(8);no=lambda e,s:cv2.resize(np.float32(q.normal(0,s,(H//e,W//e))),(W,H),interpolation=0)[...,None];lg=cv2.resize(np.float32(q.normal(0,.10,(24,14))),(W,H),interpolation=cv2.INTER_CUBIC)[...,None]
    co=np.float32(np.median(a[1180:1290,300:560].reshape(-1,3),0));pf=(np.interp(np.arange(H),[0,300,600,900,1200],[.16,.34,.60,.85,1.])[:,None]*np.interp(np.arange(W),[0,300,800],[.55,.9,1.])[None,:])[...,None];b=np.clip(co*pf*1.5*(1+no(10,.16)+no(20,.10)+lg),0,255)
    jt=np.zeros((H,W),np.uint8);[cv2.line(jt,p,r,255,10) for p,r in (((0,470),(1080,440)),((0,780),(1080,770)),((330,470),(250,780)),((620,110),(560,460)),((600,775),(470,1140)))];b=(b*(1-.45*(cv2.GaussianBlur(jt,(5,5),0)[...,None]/255.))).astype(np.uint8)
    f=grao(larga('punho7',27),b,f);an=aneis(7,AN7+((560,945,330,72),),pr,780,30.);S['d7']=aneis(7,AN7,pr,780,14.);linha_(7,RA7)
    for d in an:f=(f*(1-d)+b*d).astype(np.uint8)
    return f
@guarda
def f8():
    f=FU('8',8,['ap8'],(),5);return semchama(f,915,1235,1040,1385)
@guarda
def f9():return limpo_('9',9,[mp([(925,735),(935,700),(940,620),(970,570),(1005,580),(1005,620),(985,650),(985,700),(950,745),(930,745)])] if ('lp','9') not in S else [],3)
@guarda
def f10():return limpo_('10',10,[mp([(540,722),(545,690),(490,640),(490,570),(560,500),(490,420),(490,360),(545,300),(590,300),(520,390),(600,490),(600,540),(530,610),(575,680),(565,722)])] if ('lp','10') not in S else [],5)
@guarda
def f12():
    a=A3(12);y=np.where(YY>850,850-tri(YY-850,60),YY);g=(a[y,490+tri(XX-490,40)]*.9).astype(np.uint8);m=mp([(120,590),(470,590),(480,900),(405,1000),(300,1010),(200,1008),(120,1000)]);k=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),12);k[YY>1006]=0;f=(g*k[...,None]+a*(1-k[...,None])).astype(np.uint8)
    cv2.rectangle(f,(288,972),(312,1046),(14,6,18),-1);cv2.rectangle(f,(294,978),(304,1040),(58,30,50),-1);return f
@guarda
def fcorre():
    a=outra('ep04',4);tit=mp([(20,1050),(80,950),(180,900),(260,880),(320,840),(430,810),(500,770),(490,700),(455,660),(465,625),(500,600),(560,605),(565,670),(600,660),(575,620),(575,575),(620,540),(690,508),(760,530),(765,570),(755,600),(765,635),(755,680),(720,690),(745,740),(735,870),(800,860),(880,800),(940,780),(945,800),(890,850),(840,920),(740,960),(770,1030),(775,1160),(765,1210),(820,1225),(820,1250),(700,1285),(690,1180),(670,1080),(620,1100),(550,1210),(520,1260),(500,1330),(545,1370),(530,1400),(385,1380),(420,1300),(425,1210),(470,1150),(360,1170),(340,1200),(180,1225),(90,1160),(80,1110),(140,1060)])
    c,m=corta('corre',4,[[(20,1050),(80,950),(180,900),(260,880),(320,840),(430,810),(500,770),(530,700),(570,672),(600,660),(575,620),(575,575),(620,540),(690,508),(760,530),(765,570),(755,600),(765,635),(755,680),(720,690),(745,740),(735,870),(725,960),(770,1030),(775,1160),(765,1210),(820,1225),(820,1250),(700,1285),(690,1180),(670,1080),(620,1100),(550,1210),(520,1260),(500,1330),(545,1370),(530,1400),(385,1380),(420,1300),(425,1210),(470,1150),(360,1170),(340,1200),(180,1225),(90,1160),(80,1110),(140,1060)]],None,a)
    # sem arco, sem aljava e sem flechas
    fora=mp([(440,600),(570,595),(572,662),(560,690),(520,720),(530,800),(490,800),(480,700),(445,660)],[(722,880),(960,760),(960,810),(850,930),(735,972)]);m=cv2.morphologyEx(np.where(fora>0,0,m).astype(np.uint8),cv2.MORPH_OPEN,np.ones((15,15),np.uint8))
    arco=np.zeros((H,W),np.uint8);cv2.polylines(arco,[np.int32([(270,1100),(330,1072),(440,1066),(510,1035),(575,1008)])],False,255,24);cv2.polylines(arco,[np.int32([(640,985),(700,960),(760,935)])],False,255,26);cv2.polylines(arco,[np.int32([(310,1066),(440,1008),(585,945)])],False,255,10)
    a2=preenche(a,arco,3);S['corre']=(np.dstack([a2,m]),m)
    f=preenche(a,tit,9);M=cv2.dilate(tit,np.ones((21,21),np.uint8))>0;g=f.copy();g[:,:850]=f[:,230:];f=grao(M&(YY>480)&(YY<1000)&(XX>560),g,f);f=grao(M&(YY>=985)&(YY<1400)&(XX>365),np.where((YY<1235)[...,None],a[YY,800+tri(XX-800,180)],a[YY,560+tri(XX-560,130)]),f);f=grao(M&(YY>=900)&(YY<1400)&(XX<=365),np.where((YY<1235)[...,None],a[YY,800+tri(XX-800,180)],a[YY,560+tri(XX-560,130)]),f);f=grao(M&(XX>=330)&(XX<600)&(YY>560)&(YY<1000),a[YY,968+tri(XX-968,105)],f);return f[:,::-1]
def sala(b,n,t,jy=(30,350),by=(160,390),bx=((250,336),(740,830))):
    "o salao respira: neve na janela e estandartes"
    janneve(b,n,t,(410,jy[0],672,jy[1]))
    for i,(x0,x1) in enumerate(bx):b=pano2(b,x0,by[0],x1,by[1],t,6,i*1.6)
    return b
def voz_sobe(b,x,y,t,t0,n=3,r=330,c=(226,160,255),d=1.1,a0=1.15,a1=1.85):
    "arcos de som saindo da rachadura"
    for j in range(n):
        u=(t-t0-.15*j)/d
        if 0<u<1:
            q=30+r*u;k=(1-u)**1.2*.9
            for a in np.linspace(math.pi*a0,math.pi*a1,int(10+22*u)):px(b,int(x+q*math.cos(a)+4*math.sin(a*9+t*20))//5*5,int(y+q*math.sin(a))//5*5,int(7+5*k),tuple(int(v*(.35+.65*k)) for v in c))
def zoomtexto(s,z0,c,z):
    g=tt(s,'px700',z0,c,3,4);return cv2.resize(g,None,fx=z,fy=z,interpolation=0)
def texto(b,s,cx,cy,c=(255,232,255),z=1.,k=1.,tam=30):
    if z<.08 or k<=0:return
    g=zoomtexto(s,tam,c,z);cola(b,g,cx-g.shape[1]/2,cy-g.shape[0]/2,k)
def tinge(b,m):return cv2.transform(b,np.float32(m))
def borda(b,k,cx=540,cy=900):
    "a sombra fecha em volta"
    if k<=0:return b
    v=np.clip(1.25-np.hypot((XX[::8,::8]-cx)/700.,(YY[::8,::8]-cy)/1050.),0,1);v=cv2.resize((1-k*(1-np.clip(v,.0,1))).astype(np.float32),(W,H))[...,None];return (b*v).astype(np.uint8)
# ---- 1. A mentira
def c1(t):
    tv,td,tp,tT,tr,tm=w(1,'voz'),w(1,'debaixo'),w(1,'pergunta'),w(1,'Tito'),w(1,'respondeu'),w(1,'mentira');b=sala(f1().copy(),1,t);h=bate(t,(tv,td),.7);men=lp(t,tm-.02,tm+.10);hm=bate(t,(tm,),.9)
    b=esc(b,.84+.10*h);pulsa(b,1,-.30+.9*h+.12*math.sin(t*5)+.9*hm,(0,1360,1080,1530));glow(b,540,1400,520,(180,60,255),.12+.35*h+.25*hm)
    # ele respira pesado, a mao aperta a boca
    b=respira(b,(210,760,860,1240),t,9,2.4);so=abs(math.sin(t*3.2))**3;b=deform(b,(330,640,700,1120),lambda ux,uy:(1.5*men*math.sin(t*40)*jan(ux,uy),(-9*so+20*men)*jan(ux,uy)));b=vento(b,(330,650,660,880),t,5,0,1.9)
    b=deform(b,(620,1180,770,1370),lambda ux,uy:(5*men*math.sin(t*26)*jan(ux,uy),0*ux))
    bl=pc(t,(tv+.25,tT+.2,tm+.55));cp=pele(1,520,870)
    for x in (490,566):palp(b,x,920,21,12,bl,cp)
    lagrima(b,(478,940),(440,1060),(t-tT-.1)/1.0,9);lagrima(b,(584,938),(600,1000),(t-tm-.15)/.9,9);lagrima(b,(478,940),(440,1060),(t-tm-.7)/.9,9)
    chamag(b,140,1262,98*(1-.45*hm),.10+.08*math.sin(t*2)+.8*hm,t,0,4);glow(b,200,1330,260,(255,140,50),.22*fl(t))
    for k in(tv,td):voz_sobe(b,540,1420,t,k,3,420)
    # a pergunta sobe da rachadura ate ele
    u=(t-tp+.1)/.9
    if 0<u<1.25:q=ez(min(1,u));texto(b,'?',540+8*math.sin(t*9),1400-360*q,(255,226,255),.7+1.1*q,min(1,(1.25-u)*5),44)
    subir(b,540,1420,420,t,26,420,k=.5);poeira(b,t,26)
    if men>0:onda(b,540,1430,t-tm,700,.14,(255,150,200),70,14,1.);r=1-.20*men;b=tinge(b,[[1+.06*men,0,0],[0,r,0],[0,0,1-.10*men]])
    if 0<=t-tm<.08:b=cv2.add(b,np.full_like(b,70))
    s=sac(t-tm,22,.45)
    if t<tp-.05:return cam(b,540,1330,2.0-.10*t,0,2*math.sin(t*30)*h)
    if t<tT-.1:e=ez((t-tp+.05)/.7);return cam(b,540-20*e,1330-360*e,1.9-.1*e)
    if t<tm-.03:return cam(b,520,945,2.05+.14*(t-tT))
    e=ez((t-tm)/.25);b=borda(b,.75*men,540,1000);return cam(b,530,960+50*e,2.3-1.0*e+.04*(t-tm),0,s)
# ---- 2. Correu na neve e acordou o Noro
def corre(t,ph,k):
    fcorre();c=S['corre'][0];s=math.sin(ph)*k
    c=deform(c,(372,1090,600,1410),lambda ux,uy:(-46*s*uy**1.2*np.clip(uy*5,0,1),26*max(0,-s)*uy));c=deform(c,(640,1030,860,1300),lambda ux,uy:(46*s*uy**1.2*np.clip(uy*5,0,1),26*max(0,s)*uy))
    c=deform(c,(520,810,660,1040),lambda ux,uy:(22*s*uy*np.sin(np.pi*np.clip(ux,0,1)),0*ux))
    c=deform(c,(0,780,470,1240),lambda ux,uy:(11*np.sin(t*7-ux*5)*(1-ux)*np.clip(ux*8,0,1),28*np.sin(t*8-ux*6)*(1-ux)*np.clip(ux*8,0,1)*np.sin(np.pi*np.clip(uy,.05,.95))))
    return deform(c,(560,495,720,660),lambda ux,uy:(7*np.sin(t*7+uy*4)*(1-ux)*np.sin(np.pi*uy),0*ux))
def fuga2(t,tv,tc,tf):
    b=fcorre().copy();h=bate(t,(tv,),.8);glow(b,198,400,240,(190,70,255),.55+.5*h);glow(b,198,425,90,(226,160,255),.5+.5*h)
    for i,(x,y,r) in enumerate(((985,515,170),(830,658,130),(684,608,80),(727,738,70))):glow(b,x,y,r,(50,130,255),.42*fl(t,i))
    u=max(0,t-tc+.25);X=180+(470/max(.5,tf-tc+.25))*u;Y=1240+70*lp(t,tc,tf);z=.50+.26*lp(t,tc-.2,tf);ph=t*15;c=corre(t,ph,1.15);pu=-16*abs(math.sin(ph))*z
    if t>tc-.3:
        som_chao(b,X+20,Y+6,220*z,24*z,.5);b=camada(b,c,X-600,Y-1380+pu,z,600,1380,5+2*math.sin(ph))
        R=random.Random(5)
        for i in range(34):q=(t*2.1+i/34)%1;px(b,(X-R.uniform(-20,260)*q*z)//4*4,(Y-R.uniform(20,190)*4*q*(1-q)*z)//4*4,max(4,int(R.choice([8,12,16])*z)),(206,216,255))
        puf(b,X+110*z,Y-760*z,t,.8,.2,-1.2,-.3,44)
    neve(b,t,100,300,-240)
    e=lp(t,tc-.35,tc+.05);b=cam(b,250*(1-e)+(X+40)*e,430*(1-e)+(Y-330*z-60)*e,2.0-.35*e-.15*lp(t,tc,tf),0,3*math.sin(ph*2)*e)
    a=1-lp(t,tc+.25,tc+.45);placa(b,[],t,0) if False else None
    if a>0:b[:620]=(b[:620]*(1-.5*a*np.linspace(1,0,620)[:,None,None])).astype(np.uint8);cen(b,tt('EPISÓDIO','px700',34,CL,3),540,210,a);cen(b,tt('7','ps',56,Y2,3),540,345-(20 if t<.12 else 0),a)
    return b
def trono2():
    if 'tr2' not in S:S['tr2']=cv2.resize(outra('ep06',1)[560:1420,110:970],(246,246),interpolation=cv2.INTER_AREA)
    return S['tr2'].copy()
def c2(t):
    tv,tc,ta,tN,tt_,tp,tl=w(2,'voz'),w(2,'correu'),w(2,'acordar'),w(2,'Noro'),w(2,'Tem'),w(2,'presa'),w(2,'embaixo');tf=ta-.18
    if t<tf:return fuga2(t,tv,tc,tf)
    b=f2().copy();fim=PRE[2]+TP['2']['d'];q=t-tf;ba=max(0,1-q/.5);b=deform(b,(20,640,110,800),lambda ux,uy:(16*math.exp(-q*2.2)*np.sin(q*16)*uy*np.sin(np.pi*ux),0*ux));fo=1 if t>ta else 0
    b=fogo(b,(630,500,750,572),t,8);glow(b,695,560,300,(255,130,40),.30*fl(t));glow(b,176,240,190,(90,140,255),.25)
    vt=fala(t,tt_,fim);b=fecha(b,(445,515,500,580),16*(1-vt)-4);palp(b,466,504,14,12,pc(t,(tN+.1,tp+.35)),pele(2,452,540));b=vento(b,(290,350,545,530),t,6,0,2.6);b=vento(b,(190,560,300,900),t,12,1,4.);b=vento(b,(320,560,560,760),t,5,2,3.);b=respira(b,(240,560,500,900),t,10,6.5)
    jab=bate(t,(tt_,tp,tl),.45);c=CT('braco2')[0];M=cv2.getRotationMatrix2D((270,620),-5*jab+1.5*math.sin(t*5),1);M[0,2]-=16*jab;b=camada(b,cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_LINEAR),0,0)
    # Noro acorda no susto
    su=bate(t,(ta+.05,),.7);b=deform(b,(560,430,1079,1040),lambda ux,uy:(0*ux,26*su*jan(ux,uy)));b=respira(b,(680,640,1040,960),t,8,3.2);b=vento(b,(800,450,1050,680),t,5+10*su,1,3.)
    ar=max(su,lp(t,tp-.05,tp+.1));b=deform(b,(845,535,905,600),lambda ux,uy:((uy*0),(uy-.5)*-16*ar*jan(ux,uy)));palp(b,864,568,15,13,0 if t>ta+.1 and t<tp+.5 else (.55 if t<ta else pc(t,(tp+.6,))),pele(2,900,590));b=fecha(b,(812,585,868,640),10-18*ar)
    R=random.Random(4)
    for i in range(70): # neve entra pela porta aberta
        u=(t*R.uniform(.45,.9)+i/70)%1;x=110+330*u*R.uniform(.5,1.3);y=R.uniform(80,1000)+420*u;s=R.choice([6,8,12])
        if y<1400:px(b,x//4*4,y//4*4,s,tuple(int(v*(1-.5*u)) for v in (214,222,255)))
    for i in range(18):u=(t*.5+i/18)%1;px(b,(695+R.uniform(-50,50)+16*math.sin(i+t*3))//5*5,(560-120*u)//5*5,6,(255,int(190-90*u),60))
    puf(b,530,545,t,.95,0,1,-.25,48)
    s=sac(q,22,.35)
    if t<tt_-.12:return cam(b,790+30*ez(q),640-10*q,1.62+.06*q,0,s)
    if t<tp-.1:return cam(b,390,600,1.72+.07*(t-tt_),0,sac(t-tt_,8,.25))
    e=ez((t-tp+.1)/.3);b=cam(b,390+150*e,600+110*e,1.75-.60*e+.03*(t-tp),0,sac(t-tp,16,.35));balao(b,660,225,trono2(),t,tp-.06,DU[2]+1,(214,150,255),-1);return b
# ---- 3. Noro nao riu
def c3(t):
    tn,tr,tv,tp,tT,ts=w(3,'não'),w(3,'riu'),w(3,'vento'),w(3,'proibiu'),w(3,'Tito'),w(3,'salão');b=f3().copy();fim=PRE[3]+TP['3']['d'];hp=bate(t,(tp,),.6);raj=lp(t,tv-.35,tv)*(1-lp(t,tp-.2,tp+.3))
    b=fogo(b,(500,470,645,602),t,12+10*raj,0,-16*raj);glow(b,570,560,380,(255,130,40),.32*fl(t)*(1-.35*raj))
    for i in range(20):R=random.Random(i);u=(t*.5+i/20)%1;px(b,(570+R.uniform(-60,60)-120*raj*u+14*math.sin(i+t*3))//5*5,(560-220*u)//5*5,6,(255,int(200-90*u),60))
    janneve(b,3,t,(0,20,165,420));glow(b,72,172,170,(110,150,255),.25)
    # Tito baixa a cabeca quando ouve a proibicao
    ab=lp(t,tT-.1,tT+.45);b=deform(b,(50,290,500,800),lambda ux,uy:(6*ab*jan(ux,uy),(-26*ab+3*math.sin(t*1.9))*jan(ux,uy)));b=vento(b,(60,320,490,560),t,6+12*raj,0,2.+2*raj);b=vento(b,(0,600,330,1000),t,6+10*raj,1,2.2);b=respira(b,(0,800,340,1180),t,7,1.9)
    # Noro: sobrancelha baixa, olho, boca, respiracao
    fr=lp(t,tn-.05,tn+.15);b=vento(b,(830,300,1079,620),t,6+10*raj,1,1.9);b=deform(b,(730,440,900,540),lambda ux,uy:(0*ux,-9*fr*np.cos((ux-.3)*2.6)*jan(ux,uy)));palp(b,805,520,26,15,pc(t,(.45,tr+.25,tv+.2,tT)),pele(3,820,565));vt=fala(t,w(3,'Disse'),tv+.35)+fala(t,tp,fim);b=fecha(b,(748,595,810,645),-12*vt)
    b=respira(b,(740,860,1079,1250),t,9,1.8);b=vento(b,(660,690,900,880),t,5,2,2.)
    # a mao sobe e manda parar
    sb=ez((t-tp+.16)/.20);q=max(0,t-tp-.04);an=62*(1-sb)-5*math.exp(-q*8)*math.sin(q*30)*(q>0);c=CT('mao3')[0]
    M=cv2.getRotationMatrix2D((690,985),an,1);b=b if sb<.03 else camada(b,cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_LINEAR),-14*hp,150*(1-sb))
    if raj>0:
        R=random.Random(9)
        for i in range(70):
            u=(t*R.uniform(1.2,2.2)+i/70)%1;x=-40+1160*u;y=R.uniform(60,1250)+60*math.sin(u*6+i);s=R.choice([5,8,10]);k=raj*(1-.6*u);X,Y=int(x//4*4),int(y//4*4);p=b[max(0,Y):Y+s,max(0,X):max(0,X+s*3)]
            if p.size:p[:]=np.uint8(p*(1-k)+np.array((206,220,255))*k)
    if t<tr+.45:return cam(b,830,560,1.85+.05*t)
    if t<tp-.20:q=t-tr-.45;return cam(b,470+60*ez(q/1.2),560,1.18+.04*q,0,0)
    if t<tT+.25:return cam(b,560,800,1.34+.05*(t-tp),0,sac(t-tp-.02,20,.35))
    e=ez((t-tT-.25)/.5);return cam(b,560-240*e,800-130*e,1.36+.42*e+.05*(t-tT))
# ---- 4. Ele voltou
PE4=((505,1300),(425,1355),(470,1430),(350,1505))
def anda4(t,ph,k):
    c=CT('tito4')[0];s=math.sin(ph)*k
    c=deform(c,(455,900,590,1275),lambda ux,uy:(7*s*uy*np.sin(np.pi*ux),(34*max(0,s))*uy*np.clip((1-uy)*14,0,1)));c=deform(c,(415,1020,478,1195),lambda ux,uy:(-6*s*uy*np.sin(np.pi*ux),30*max(0,-s)*uy*np.clip((1-uy)*14,0,1)))
    c=deform(c,(120,620,500,1160),lambda ux,uy:(12*np.sin(t*4-ux*5)*(1-ux)*np.clip(ux*8,0,1),20*np.sin(t*4.4-ux*6)*(1-ux)*np.clip(ux*8,0,1)*np.sin(np.pi*np.clip(uy,.04,.96))));return vento(c,(445,360,640,490),t,6,0,3)
def c4(t):
    tp,tn,tN,ts,te,tv=w(4,'prometeu'),w(4,'não'),w(4,'Na'),w(4,'seguinte'),w(4,'ele'),w(4,'voltou');cA=tN-.15
    if t<cA: # a promessa, com a cabeca baixa
        b=f3().copy();b=fogo(b,(500,470,645,602),t,12);glow(b,570,560,380,(255,130,40),.32*fl(t));janneve(b,3,t,(0,20,165,420));si=bate(t,(tp,tn),.55);b=deform(b,(50,290,500,800),lambda ux,uy:(0*ux,(-24*abs(math.sin(min(1,si)*math.pi))-10)*jan(ux,uy)));b=vento(b,(60,320,490,560),t,6,0,2.)
        palp(b,322,612,24,8,0);vt=fala(t,w(4,'Tito'),w(4,'voltava')+.3);b=fecha(b,(265,680,330,725),-9*vt)
        b=camada(b,CT('mao3')[0],0,26*lp(t,tp,cA),1);ol=lp(t,w(4,'voltava')-.1,w(4,'voltava')+.2);return borda(cam(b,300,600,1.95+.10*t+.12*ol),.35*ol,540,960)
    f4();b=f4().copy();u=t-cA;ce=lp(t,te-.45,te+.1);mk=S['pg4'];an=1-lp(t,tv+.25,tv+.6);ti=te-.75
    # pegadas aparecem atras dele; ele vem de perto para longe
    v=max(0,min(1,(t-ti)/(tv+.45-ti)));v=1-(1-v)**1.4;z=1.22-.22*v;dx=-90*(1-v);dy=215*(1-v);pe=1275+dy
    m=np.zeros((H,W,1),np.float32);y=int(max(0,min(H,pe+10)));m[y:]=mk[y:];m*=(t>ti);b=(b*(1-m)+S['pg4a']*m).astype(np.uint8)
    ab=.25+.75*lp(t,tv-.05,tv+.2)
    cv2.rectangle(b,(int(722-3-5*ab),108),(int(722+3+5*ab),800),(240,120,255),-1);cv2.rectangle(b,(int(722-1-2*ab),112),(int(722+1+2*ab),800),(255,232,255),-1);glow(b,722,470,300,(190,70,255),.35*ab+.05*math.sin(t*5));glow(b,722,790,360,(200,80,255),.45*ab)
    for i,(x0,x1) in enumerate(((288,380),(1000,1079))):b=pano2(b,x0,290,x1,570,t,8,i*1.5)
    glow(b,148,93,150+20*math.sin(t*2),(110,150,255),.35)
    if t>ti:
        ph=(t-ti)*9;c=anda4(t,ph,an);som_chao(b,500+dx,pe+2,130*z,22*z,.55);palp(c,576,482,11,9,pc(t,(tv+.55,tv+1.2)),pele(4,560,500));b=camada(b,c,dx,dy-9*abs(math.sin(ph))*an,z,500,1275,1.2*math.sin(ph)*an)
        vx,vy=500+(692-500)*z+dx,1275+(884-1275)*z+dy-9*abs(math.sin(ph))*an;chamag(b,vx,vy,62*z,.12+.25*an+.08*math.sin(t*3),t,1,4);glow(b,vx,vy+40,330,(255,140,50),.30*fl(t,2));glow(b,vx,min(1400,pe+10),280,(255,130,50),.20)
        if an<.4:puf(b,640,515,t,1.6,.2,1,-.3,40)
    neve(b,t,90,230 if t>cA+.35 else 900,-70)
    if u<.18:b=cv2.add(b,np.full_like(b,int(90*(1-u/.18))))
    if t<te-.25:return cam(b,540,760-20*u,1.02+.04*u)
    if t<tv+.9:return cam(b,540,800,1.04+.05*ez((t-te)/1.5),0,sac(t-tv,7,.3))
    e=ez((t-tv-.9)/.45);return cam(b,540+30*e,800-230*e,1.09+.75*e)
# ---- 5. Tres batidas e a resposta
def c5(t):
    t3,tp,tv,tr,th,ta,te,tc=w(5,'três'),w(5,'pedra'),w(5,'voz'),w(5,'respondeu'),w(5,'hora'),w(5,'pai'),w(5,'é'),w(5,'você');K=(t3,t3+.34,t3+.68);b=f5().copy();h=bate(t,K,.45);R_v=(tr,ta,tc);hv=bate(t,R_v,.7);b=sala(b,5,t)
    for i,d in enumerate(S['d5']):b=anel(b,d,lp(t,K[i],K[i]+.10)*(1-.75*lp(t,K[2]+.5,K[2]+2.2))+.4*bate(t,K[i+1:],.4)*(i<2),sd=i)
    on=(t-tr+.1)/.55
    pulsa(b,5,0,None,lambda y:np.ones(y.shape,np.float32)*(-.30+.06*math.sin(t*4)+.85*h+.95*hv+(1.5*np.exp(-((y-(1500-700*on))/90.)**2) if 0<on<1.2 else 0)));glow(b,600,1180,430,(190,70,255),.10+.25*h+.35*hv)
    chamag(b,948,1068,100*(1-.25*h),max(0,.18+.06*math.sin(t*3)+.45*h-.9*0*hv),t,2,4);glow(b,950,1100,280,(255,140,50),.28*fl(t))
    # cabeca: atenta, recua quando a voz responde
    rc=lp(t,ta-.03,ta+.10);b=deform(b,(215,560,600,920),lambda ux,uy:((18*rc+1.2*rc*math.sin(t*38)*max(0,1-(t-ta)))*jan(ux,uy),(14*rc+7*h+3*math.sin(t*2))*jan(ux,uy)));b=vento(b,(240,580,580,800),t,6,0,2.);ar=rc;b=deform(b,(415,755,475,825),lambda ux,uy:((ux-.5)*-14*ar*jan(ux,uy),(uy-.5)*-20*ar*jan(ux,uy)));palp(b,437-int(12*rc),792-int(8*rc),16,13,pc(t,(.3,K[2]+.45,tc+.5)),pele(5,425,835));b=fecha(b,(380,840,440,880),-14*rc)
    b=respira(b,(0,640,300,1000),t,10,2.1+1.5*rc);b=vento(b,(0,620,300,1100),t,6,1,1.7)
    # o braco sobe e cai em cada batida
    P=[(0,20),(K[0]-.14,40),(K[0],0),(K[0]+.10,2),(K[1]-.10,32),(K[1],0),(K[1]+.10,2),(K[2]-.10,38),(K[2],0),(K[2]+.5,0),(K[2]+.9,0),(99,0)];an=float(np.interp(t,[p[0] for p in P],[p[1] for p in P]))+7*rc
    som_chao(b,520+an*2,1312,110,18,.6-.01*an);b=camada(b,CT('braco5')[0],0,0,1,345,1100,an);mg=S.setdefault('mg5',np.dstack([A3(5),cv2.GaussianBlur(mp([(268,1060),(300,1030),(395,1020),(424,1060),(420,1085),(335,1112),(315,1150),(285,1130)]),(3,3),0)]));b=camada(b,mg)
    for i,k in enumerate(K):
        onda(b,540,1306,t-k,300+110*i,.27,(246,170,255),56,13,.8);po(b,t-k,1320,18+8*i,(190,120,230));faisca(b,545,1290,t-k,10,i,(240,170,255),260)
    for k in R_v:voz_sobe(b,600,1180,t,k,3,360)
    # a resposta sobe pela rachadura
    for s,k,x,y in(('PAI,',ta,745,770),('É VOCÊ?',te,745,870)):
        u=(t-k)/.5
        if u>0:q=ez(min(1,u));texto(b,s,640+(x-640)*q+3*math.sin(t*14),1120+(y-1120)*q,(255,226,255),.55+.45*q,min(1,u*4),18)
    subir(b,630,1000,70,t,26,420,k=.4+.5*min(1,hv));poeira(b,t,24);s=sum(sac(t-k,13+4*i,.3) for i,k in enumerate(K))+sac(t-ta,10,.35)
    if t<K[2]+.55:return cam(b,520,1160,1.45+.12*min(3,sum(t>=k for k in K))+.03*t,0,s)
    if t<ta-.06:e=ez((t-K[2]-.55)/.4);return cam(b,520+90*e,1160-120*e,1.8-.55*e,0,s)
    e=ez((t-ta+.06)/.3);return cam(b,610-20*e,1000-130*e,1.3+.28*e+.05*(t-ta),0,s)
# ---- 6. Qual e o seu nome?
def c6(t):
    ta,tE,tq,tn,tN,tr=w(6,'amigo'),w(6,'E'),w(6,'qual'),w(6,'nome'),w(6,'Ninguém'),w(6,'respondeu');b=sala(semch6().copy(),6,t);sil=lp(t,tN-.05,tN+.5);h=bate(t,(ta,tq),.6)
    pulsa(b,6,-.15+.25*math.sin(t*3)*(1-sil)+.5*h-.60*sil,(430,1390,760,1520));glow(b,590,1450,300,(190,70,255),(.16+.25*h)*(1-sil))
    vt=fala(t,w(6,'Tito')+.1,ta+.45)+fala(t,tq,tn+.4);b=fecha(b,(435,880,505,935),15*(1-vt)-5);cl=lp(t,tE,tq);b=deform(b,(290,590,670,980),lambda ux,uy:((5*math.sin(t*1.6)-10*cl)*jan(ux,uy),(-14*cl-12*sil+4*math.sin(t*2.1))*jan(ux,uy)));b=vento(b,(310,600,655,830),t,5,0,1.8)
    bl=pc(t,(.5,ta+.25,tn+.55,tr+.5));cp=pele(6,470,870);dy=int(8*cl+7*sil);palp(b,486,838+dy,22,13,bl,cp);palp(b,541,860+dy,15,12,bl,cp)
    # mao no peito: amigo
    am=bate(t,(ta,ta+.28),.3);b=deform(b,(250,960,500,1130),lambda ux,uy:(0*ux,(16*am+2*math.sin(t*2))*jan(ux,uy)));b=respira(b,(90,800,640,1180),t,9*(1-.5*sil),1.9);b=vento(b,(0,760,320,1380),t,6,1,1.5)
    b=deform(b,(490,1180,620,1340),lambda ux,uy:(0*ux,9*abs(math.sin(t*6))*(t>tr)*(t<tr+.7)*jan(ux,uy)))
    chamag(b,895,1232,112,(.16+.07*math.sin(t*2.6))*(1-sil)+.02,t*(1 if sil<1 else .35),3,5);glow(b,895,1260,330,(255,140,50),.30*fl(t))
    # as letras da pergunta caem na rachadura
    for i,c in enumerate('NOME?'):
        u=(t-tn+.18-.06*i)/.24
        if u>0:
            f=(t-tn-.36-.11*i)/.5;x,y,z=655+i*60,830-26*math.sin(min(1,u)*math.pi),min(1,u)
            if f>0:f=min(1,f);x=x+(590+14*i-28-x)*ez(f);y=y+(1452-y)*f**2;z=1-.72*f
            if f<1:texto(b,c,x,y,Y2,z,1,22)
            elif t-tn-.36-.11*i<.8:onda(b,590,1452,t-tn-.86-.11*i,120,.3,(255,226,150),16,7,.3)
    subir(b,590,1440,50,t,14,260,k=.5*(1-sil));poeira(b,t*(1-.0*sil),22)
    if sil:b=esc(b,1-.22*sil)
    if t<tE-.05:return cam(b,450,930,1.62+.05*t)
    if t<tn+.35:e=ez((t-tE+.05)/.6);return cam(b,450+120*e,930+30*e,1.72-.40*e)
    if t<tr+.25:e=ez((t-tn-.35)/.6);return cam(b,570+20*e,960+320*e,1.32+.42*e+.05*(t-tn))
    e=ez((t-tr-.25)/.7);return cam(b,590-130*e,1280-340*e,1.82-.02*e+.04*(t-tr))
@guarda
def semch6():return semchama(A3(6),860,1110,965,1225)
# ---- 7. O pai
LUA7=None
def luas(b,t,t0,t1,n=4,y=230,k=1.):
    "noites passando: a lua cruza o alto da cena varias vezes"
    if not t0<t<t1:return
    u=(t-t0)/(t1-t0)*n
    for i in range(n):
        q=u-i
        if -.05<q<1.05:
            x=int(330+760*q);Y=int(y+150-150*math.sin(math.pi*min(1,max(0,q))));m=cv2.resize(A3(4)[36:150,92:206],(150,150),interpolation=0);e=np.zeros((150,150),np.uint8);cv2.circle(e,(75,75),61,255,-1);kk=k*min(1,math.sin(math.pi*min(1,max(0,q)))*3);glow(b,x,Y,260,(110,150,255),.5*kk);cola(b,np.dstack([m,e]),x-75,Y-75,kk)
def memoria(t,pos,h,pul,an=(0,0,0),op=1.,lua=None):
    b=f7().copy();lua and luas(b,t,*lua)
    for i,d in enumerate(S['d7'][:2]):b=anel(b,d,an[i],(190,120,210),sd=i+5)
    pulsa(b,7,0,None,lambda y:np.float32(pul+.9*h)*np.ones(y.shape,np.float32));glow(b,760,820,520,(170,70,240),.10+.30*h)
    if pos is not None:
        dx,dy,ro=pos;al=min(1,math.hypot(dx,dy)/300);som_chao(b,450+dx*.3,985,300-90*al,50-16*al,(.65-.4*al)*op);c=CT('punho7')[0]
        if op<1:c=c.copy();c[...,3]=(c[...,3]*op).astype(np.uint8)
        b=camada(b,c,dx,dy,1,150,150,ro)
    return b
def golpe(t,K,alto=230):
    "altura do punho: sobe antes de cada batida e cai nela"
    P=[(-9,alto)]
    for i,k in enumerate(K):P+=[(k-.13,alto*(1 if i==0 else .62)),(k,0),(k+.07,0)]
    return float(np.interp(t,[p[0] for p in P],[p[1] for p in P]))
def c7(t):
    tv,tp,tE,tn,t3,tq,te,ts,ta=w(7,'voz'),w(7,'pai'),w(7,'Ele'),w(7,'noite'),w(7,'três'),w(7,'Queria'),w(7,'eu')-.04,w(7,'estou')+.12,w(7,'aqui')+.20;K=(t3,t3+.32,t3+.64);KK=(te,ts,ta);T=K+KK;h=bate(t,T,.45)
    ent=ez((t-tp+.15)/.9);alt=golpe(t,K) if t<tq-.1 else 200*lp(t,tq-.1,te-.2) if t<te-.16 else golpe(t,KK,200)
    resp=8*math.sin(t*1.8);pos=(-alt*.55-620*(1-ent),-alt-560*(1-ent)+resp*(alt>20),-.022*alt) if t>tp-.2 else None
    an=[sum(.95*max(0,1-(t-k-.05*i)/.75) for k in T if t>=k+.05*i) for i in range(2)];b=memoria(t,pos,h,-.25+.18*math.sin(t*3)+.5*bate(t,(tv,),.8),an,1.,(tE+.1,t3-.25,3,150,.8))
    if t<tp:voz_sobe(b,760,900,t,tv-.1,4,480)
    for i,k in enumerate(T):onda(b,470,985,t-k,560,.26,(214,150,240),60,15,.8);po(b,t-k,1000,26,(150,100,180));faisca(b,470,980,t-k,14,i,(214,160,240),420)
    subir(b,720,1000,60,t,20,500,(190,130,230),k=.5);poeira(b,t,26,(170,140,210));s=sum(sac(t-k,18,.3) for k in T)
    b=borda(b,.55,540,820)
    if t<t3-.3:b=cam(b,560,800,1.06+.03*t,0,s)
    elif t<tq:b=cam(b,520,860,1.22+.05*sum(t>=k for k in K),0,s)
    else:b=cam(b,540,800,1.05+.03*(t-tq),0,s)
    # cada batida vira uma palavra
    for p,k,x,y in(('EU',te,215,250),('ESTOU',ts,500,250),('AQUI',ta,850,250)):
        q=t-k
        if q>=0:z=1+.5*max(0,1-q/.16);texto(b,p,x,y,(255,226,255),z,1,26)
    return b
# ---- 8. Contou nos dedos
PONTAS=((0,0),(28,-28),(92,-88),(172,-112))
def geada(b,k):
    if k<=0:return
    if 'gd' not in S:
        R=np.random.default_rng(4);r=cv2.resize(R.random((H//12,W//12)).astype(np.float32),(W,H),interpolation=0);d=np.minimum(np.minimum(XX,W-1-XX),np.minimum(YY,H-1-YY)).astype(np.float32);g=np.zeros((H,W),np.uint8);q=random.Random(7)
        for i in range(60): # galhos de gelo
            l=i%4;x,y=(q.uniform(0,W),0) if l==0 else (0,q.uniform(0,1450)) if l==1 else (W,q.uniform(0,1450)) if l==2 else (q.choice((0,W)),q.uniform(0,300));a=math.atan2(800-y,540-x)+q.uniform(-.5,.5)
            for j in range(q.randrange(8,26)):
                X,Y=x+12*math.cos(a),y+12*math.sin(a);cv2.line(g,(int(x),int(y)),(int(X),int(Y)),255-j*7,6)
                if j%3==1:
                    for s in(-1,1):cv2.line(g,(int(X),int(Y)),(int(X+34*math.cos(a+s)),int(Y+34*math.sin(a+s))),240-j*7,5)
                x,y=X,Y;a+=q.uniform(-.12,.12)
        S['gd']=(d+r*90,cv2.resize(cv2.resize(g,(W//6,H//6),interpolation=cv2.INTER_AREA),(W,H),interpolation=0))
    d,g=S['gd'];m=np.clip((150*k-d)/70,0,1)*.62;m=np.maximum(m,np.clip((g.astype(np.float32)-255*(1-k))/60,0,1)*(g>0)*.85)[...,None];b[:]=(b*(1-m)+np.float32((196,222,255))*m).astype(np.uint8)
def c8(t):
    tu,tn,tp,tnv,tm,tT,tc,td,tg=w(8,'uma'),w(8,'noite'),w(8,'pai'),w(8,'veio'),w(8,'mais'),w(8,'Tito'),w(8,'contou'),w(8,'dedos'),w(8,'gelou');cB=tT-.12
    if t<cB: # a pedra vazia: a mao se desfaz
        op=1-lp(t,tp-.1,tnv);b=memoria(t,(-90-60*lp(t,tp,tnv),-150-70*lp(t,tp,tnv)+6*math.sin(t*2),-3),0,-.20+.14*math.sin(t*3)-.45*lp(t,tnv,tm+.2),(0,0),op,(tu-.1,tnv,1,150,.8)) if op>.01 else memoria(t,None,0,-.20+.14*math.sin(t*3)-.45*lp(t,tnv,tm+.2))
        if 0<op<1:
            R=random.Random(6)
            for i in range(70):q=(1-op)*R.uniform(.5,1);px(b,(R.uniform(80,720)+150*q)//6*6,(R.uniform(300,900)-260*q)//6*6,R.choice([8,12]),(int(150*op)+40,int(100*op)+30,int(170*op)+50))
        poeira(b,t,30,(160,130,200));b=borda(b,.55+.25*lp(t,tnv,tm),620,900);e=ez((t-tp)/1.4);return cam(b,540+70*e,820+40*e,1.06+.28*e+.02*t)
    b=sala(f8().copy(),8,t,(30,290));ge=lp(t,tg-.03,tg+.18);q=max(0,t-tg)
    pos=float(np.interp(t,[tc-.05,tc+.18,tc+.45,tc+.63,tc+.90,tc+1.08],[0,1,1,2,2,3]));i=int(min(2,pos));f=pos-i;f=f*f*(3-2*f);tx=PONTAS[i][0]*(1-f)+PONTAS[i+1][0]*f;ty=PONTAS[i][1]*(1-f)+PONTAS[i+1][1]*f-34*math.sin(math.pi*f);toc=[tc-.02,tc+.18,tc+.63,tc+1.08];n=sum(t>=k for k in toc)
    b=respira(b,(0,860,960,1300),t,10*(1-ge),2.);b=vento(b,(215,345,805,680),t,6*(1-ge),0,1.8)
    # olhos seguem os dedos; arregalam no fim
    ox=(tx/172.)*7*(1-ge);ar=.35*max(0,1-q*0)*ge
    for x0,y0,x1,y1 in((420,700,516,800),(552,695,655,795)):b=deform(b,(x0,y0,x1,y1),lambda ux,uy:((-ox-(ux-.5)*-26*ge*-1)*jan(ux,uy),(3*ge*math.sin(t*41)+(uy-.5)*-20*ge)*jan(ux,uy)))
    bl=pc(t,(cB+.35,tc+.35,tc+.85));cp=pele(8,560,700);palp(b,466,750,44,32,bl,cp);palp(b,608,748,42,32,bl,cp);b=deform(b,(390,640,690,720),lambda ux,uy:(0*ux,(4*math.sin(t*2)+16*ge)*jan(ux,uy)));vt=fala(t,tc-.1,td+.3);b=fecha(b,(475,875,600,910),-9*vt-12*ge)
    b=deform(b,(510,900,880,1250),lambda ux,uy:((2.5*math.sin(t*43)*ge)*jan(ux,uy),0*ux))
    c=CT('ap8')[0];c=deform(c,(150,1000,780,1400),lambda ux,uy:(0*ux,0*ux)) if False else c
    k=np.clip((XX[1020:1400,150:620]-190)/360.,0,1)**1.3;yy,xx=np.mgrid[880:1400,150:800].astype(np.float32);kk=np.clip((xx-tx*.9-190)/360.,0,1)**1.3;cc=c.copy();cc[880:1400,150:800]=cv2.remap(c,(xx-tx*kk).astype(np.float32),(yy-ty*kk).astype(np.float32),cv2.INTER_LINEAR);b=camada(b,cc,2*math.sin(t*41)*ge,0)
    for j,kx in enumerate(toc):
        if t>=kx:
            z=1+.6*max(0,1-(t-kx)/.15);X,Y=[(535,1150),(560,960),(640,895),(722,875)][j];k_=1-.0*ge
            g=tt(str(j+1),'ps',12,Y2,3,4);g=cv2.resize(g,None,fx=z,fy=z,interpolation=0);cola(b,g,X-g.shape[1]/2,Y-g.shape[0]/2,1) if t<tg+.05 else None
    for kx in toc:faisca(b,560+tx,1050+ty,t-kx,6,3,(255,226,160),200)
    chamag(b,950,1380,126*(1-.55*ge),.20+.1*math.sin(t*2.6),t,4,5);glow(b,930,1420,330,(255,140,50),.30*fl(t)*(1-.7*ge));glow(b,520,1450,620,(190,70,255),.08)
    poeira(b,t if ge<1 else tg+.18,20)
    if ge:
        b=tinge(b,[[1-.42*ge,.08*ge,.10*ge],[.04*ge,1-.16*ge,.14*ge],[.05*ge,.10*ge,1+.08*ge]])
    s=sac(t-tg,16,.4)
    if t<tc-.15:b=cam(b,545,820,1.45+.05*(t-cB))
    elif t<tg-.05:e=ez((t-tc+.15)/.4);b=cam(b,545+35*e,820+200*e,1.45+.12*e+.04*(t-tc))
    else:e=ez((t-tg+.05)/.16);b=cam(b,580-40*e,1020-240*e,1.6+.30*e+.07*q,0,s)
    geada(b,ge*min(1,.55+.35*q));return b
# ---- 9. A noite em que o rei morreu
def c9(t):
    tF,tn,tr,tm=w(9,'Foi'),w(9,'noite'),w(9,'rei'),w(9,'morreu');q=t-tm-.05;ac=1-lp(t,tm,tm+.16);b=f9().copy();janneve(b,9,t,(75,100,285,815))
    for i,(x0,y0,x1,y1) in enumerate(((275,500,450,930),(690,480,870,1200),(840,470,1000,800))):b=vento(b,(x0,y0,x1,y1),t,8,i*1.4,1.3)
    b=deform(b,(440,500,720,620),lambda ux,uy:(0*ux,6*math.sin(t*1.4)*jan(ux,uy)))
    lu=.5+.5*math.sin(t*.8);cv=S.setdefault('fx9',cv2.resize(cv2.GaussianBlur(cv2.resize(mp([(90,330),(280,250),(900,1000),(700,1350),(330,1330)]),(W//8,H//8)),(0,0),7),(W,H)));b=cv2.add(b,cv2.merge([cv2.convertScaleAbs(cv,alpha=v*(.10+.10*lu)) for v in(.20,.35,.75)]));glow(b,234,275,190,(120,160,255),.30)
    # a vela acesa aquece o lado da cama; morre na palavra morreu
    if ac>.06:fr=.5+.5*math.sin(t*9)*lp(t,tr-.1,tm);chamag(b,942,752,104*ac*(1-.35*lp(t,tr,tm)*fr),.05+.05*math.sin(t*3)+.5*lp(t,tr,tm)*fr,t,5,4);glow(b,942,740,520,(255,150,60),.55*ac*fl(t));glow(b,760,880,420,(255,130,50),.28*ac)
    else:
        fumaca(b,944,742,t,min(1,q*3)*(1-.5*lp(t,tm+1.2,DU[9])),330,1,13);br=max(0,1-q/.9);px(b,942,746,8,(255,int(120*br),40)) if br>0 else None
    b=esc(b,1-.42*(1-ac));
    if ac<1:b=tinge(b,[[1-.15*(1-ac),0,0],[0,1-.05*(1-ac),0],[0,0,1+.10*(1-ac)]])
    poeira(b,t,40,(150,180,255))
    if t<tr-.35:e=ez(t/(tr-.35));return cam(b,250+230*e,520+290*e,1.75-.30*e)
    if t<tm+.9:e=ez((t-tr+.35)/.5);return cam(b,480+370*e,810-50*e,1.45+.55*e)
    e=ez((t-tm-.9)/1.3);return cam(b,850-310*e,760+60*e,2.0-.93*e)
# ---- 10. Cade o meu pai?
def c10(t):
    tv,tp,tn,tc,tm,tpa,tE,tve,ta=w(10,'voz'),w(10,'perguntou'),w(10,'novo'),w(10,'cadê'),w(10,'meu'),w(10,'pai'),w(10,'E'),w(10,'vela'),w(10,'apagou');V_=(tv,tc,tm,tpa);h=bate(t,V_,.55);ac=1-lp(t,ta+.02,ta+.14);q=t-ta-.1;b=f10().copy()
    # a mao treme no joelho e recua quando a vela apaga
    rc=lp(t,ta+.05,ta+.25);b=deform(b,(620,70,1060,540),lambda ux,uy:((2*math.sin(t*37)*lp(t,tc,tpa)-10*rc)*jan(ux,uy),(34*rc+4*math.sin(t*2))*jan(ux,uy)));b=respira(b,(300,0,800,300),t,9,2.2);b=vento(b,(0,0,330,640),t,10,0,1.5)
    b=esc(b,.92+.35*ac-.42*(1-ac)*lp(t,ta,ta+.3));b=tinge(b,[[1+.22*ac,.06*ac,0],[0,1+.04*ac,0],[0,0,1-.10*ac]])
    pulsa(b,10,-.10+.12*math.sin(t*4)+1.0*h+.25*(1-ac),(0,1030,260,1440));glow(b,150,1180,420,(190,70,255),.18+.42*h)
    if ac>0:
        lean=.06+.05*math.sin(t*3)+.55*h+.35*lp(t,tve,ta);chamag(b,540,736,(215-50*h-60*lp(t,tve,ta))*(.25+.75*ac),min(.98,lean),t,6,8);glow(b,540,800,620,(255,150,60),.32*ac*fl(t));glow(b,540,1130,420,(255,130,50),.20*ac)
        cv2.rectangle(b,(528,726),(550,796),(16,6,18),-1)
    else:
        fumaca(b,542,720,t,min(1,q*3),470,1,20);br=max(0,1-q/1.1)
        if br>0:cv2.rectangle(b,(530,718),(548,732),(int(255*br),int(110*br),int(50*br)),-1)
    # a voz atravessa a cena e empurra a chama
    for k in V_:
        for j in range(4):
            u=(t-k-.10*j)/.8
            if 0<u<1:
                r=60+270*u;kk=(1-u)**1.1
                for a in np.linspace(-1.30,-.62,int(8+14*u)):px(b,(160+r*math.cos(a))//6*6,(1130+r*.85*math.sin(a)+4*math.sin(t*20+a*9))//6*6,int(8+6*kk),tuple(int(v*(.62+.38*kk)) for v in(226,160,255)) if kk>.25 else (150,90,200))
    subir(b,140,1180,90,t,26,520,k=.4+.6*min(1,h));poeira(b,t,20);s=sac(t-ta-.05,10,.3)
    if t<tc-.12:e=ez(t/max(.3,tc-.3));return cam(b,330+40*e,1080-40*e,1.55-.10*e)
    if t<tE-.08:e=ez((t-tc+.12)/.5);return cam(b,370+110*e,1040-150*e,1.45-.17*e,0,0)
    e=ez((t-tE+.08)/.5);b=borda(b,.6*(1-ac),540,820);return cam(b,480+60*e,890-60*e,1.28+.30*e+.05*(t-tE),0,s)
# ---- 11. Seu pai esta viajando
def quadro_(nm,im):
    if nm not in S:S[nm]=cv2.resize(im,(246,246),interpolation=cv2.INTER_AREA)
    return S[nm].copy()
def estrada11(t):
    "a mentira: uma estrada bonita, com o sol se pondo"
    if 'e11' not in S:S['e11']=cv2.cvtColor(cv2.imread('/home/claude/g/estrada.png'),cv2.COLOR_BGR2RGB)[10:770,10:770].copy()
    b=quadro_('e11q',S['e11']);glow(b,62,60,90,(255,170,80),.5+.1*math.sin(t*4));return b
@guarda
def f11():return semlagrima(A3(11))
def semlagrima(a):
    k=cv2.GaussianBlur(mp([(764,848),(820,848),(822,1068),(764,1068)]).astype(np.float32)/255,(0,0),5)[...,None];return (a[np.where(YY>1030,1030-(YY-1030),YY),np.maximum(XX-62,0)]*k+a*(1-k)).astype(np.uint8)
def lagrima(b,p0,p1,q,s=12):
    'gota com rastro molhado'
    if not 0<q<1:return
    u=q**1.6;x=int((p0[0]+(p1[0]-p0[0])*u)//4*4);y=int((p0[1]+(p1[1]-p0[1])*u)//4*4);e=max(2,s//5)
    for i in range(int(p0[1]),y,4):
        X=int((p0[0]+(x-p0[0])*(i-p0[1])/max(1,y-p0[1]))//4*4);v=b[i:i+4,X-e:X+e];v[:]=np.uint8(v*.55+np.array((226,190,255))*.45)
    h=s//2;c=(150,110,200)
    for dx,dy,ww,hh,cc in((-h-2,-h//2,s+4,s,c),(-h//2-2,-s,h+4,s*2,c),(-h,-h//2+2,s,s-4,(226,222,255)),(-h//2,-s+4,h,s*2-8,(226,222,255)),(-h//2,-h//4,max(3,h//2),max(3,h//2),(255,255,255))):cv2.rectangle(b,(x+dx,y+dy),(x+dx+ww-1,y+dy+hh-1),cc,-1)
def c11(t):
    tb,tc,tv,tn,tco,ts,tsp,tvi,tm,tvo=w(11,'abriu'),w(11,'contar'),w(11,'verdade'),w(11,'Não'),w(11,'conseguiu'),w(11,'Só'),w(11,'seu'),w(11,'viajando'),w(11,'Mas'),w(11,'volta');b=f11().copy();fim=PRE[11]+TP['11']['d'];h=bate(t,(tv,tvi),.8)
    # boca: fechada, abre, treme, desiste, mente
    ab=lp(t,tb-.05,tb+.2)*(1-lp(t,tn,tn+.2));vt=fala(t,tsp,tvi+.6)+fala(t,tm,tvo+.35);a=46*(1-min(1,ab+vt))-16*ab-8*vt+4*ab*math.sin(t*34);b=fecha(b,(455,1085,715,1205),a);b=deform(b,(440,1080,740,1370),lambda ux,uy:(1.5*math.sin(t*36)*ab*jan(ux,uy),-(12*ab+9*vt)*jan(ux,uy)))
    # olhos: olham para nos na verdade, fogem para o lado na mentira
    lk=lp(t,tb,tb+.25)*(1-lp(t,tn-.05,tn+.15));bx=lp(t,tsp-.1,tsp+.15)
    for x0,x1,y0,y1 in((285,500,765,870),(640,850,745,850)):b=deform(b,(x0,y0,x1,y1),lambda ux,uy:((26*lk-5*bx+1.6*math.sin(int(t*15)*2.1))*jan(ux,uy),(-9*bx)*jan(ux,uy)))
    cp=tuple(int(v*k) for v,k in zip(pele(11,560,760),(.84,.72,.90)));bl=pc(t,(.3,tc+.2,tn+.1,tn+.24,tvi+.45,tvo+.3));palp(b,386,812,98,50,bl,cp);palp(b,742,792,92,50,bl,cp)
    so=lk-.6*bx;b=deform(b,(220,600,510,790),lambda ux,uy:(0*ux,(14*so+3*math.sin(t*2))*jan(ux,uy)*(.4+ux)));b=deform(b,(590,600,880,780),lambda ux,uy:(0*ux,(14*so+3*math.sin(t*2))*jan(ux,uy)*(1.4-ux)))
    b=vento(b,(0,0,1080,620),t,11,0,1.5);b=respira(b,(0,1050,1080,1540),t,12,2.)
    lagrima(b,(792,850),(794,1050),(t-tv-.1)/1.2,20);lagrima(b,(345,868),(330,1060),(t-tco)/1.2,20);lagrima(b,(792,850),(794,1050),(t-tvi-.1)/1.2,20);lagrima(b,(345,868),(330,1060),(t-tvo)/1.1,20);lagrima(b,(792,850),(794,1050),(t-tvo-.5)/1.1,20)
    glow(b,540,1380,720,(190,70,255),.16+.05*math.sin(t*4)+.22*h);subir(b,540,1420,320,t,24,900,k=.5);poeira(b,t,16)
    en=lp(t,tn-.1,tn+.3);b=esc(b,1-.18*en*(1-bx))
    if t<tn-.12:b=cam(b,550,830,1.04+.05*t);balao(b,230,330,quadro_('cama',(f9()[420:1220,130:930])),t,tv-.15,tn-.02,(128,186,255),1);return b
    if t<tsp-.1:q=t-tn+.12;return cam(b,550,860+40*ez(q),1.30+.08*q,1.2*math.sin(t*35)*max(0,1-q),0)
    q=t-tsp+.1;b=cam(b,550,880,1.06+.035*q);balao(b,230,330,estrada11(t),t,tvi-.12,DU[11]+1,Y2,1);return b
# ---- 12. A vela acendeu sozinha
def c12(t):
    tl,ta,tr,tb,tf,tE,tap,tac,ts=w(12,'Lá'),w(12,'alguém'),w(12,'riu'),w(12,'baixinho'),w(12,'feliz'),w(12,'E'),w(12,'apagada'),w(12,'acendeu'),w(12,'sozinha');ri=[tr,tr+.17,tr+.34,tb+.05,tb+.22,tf+.02,tf+.19,tf+.36];h=bate(t,ri,.22);on=lp(t,tac,tac+.14);q=t-tac
    d=f12().copy();a=A3(12).copy()
    if on<1:b=tinge(esc(d,.62),[[.52,.06,.12],[.06,.62,.10],[.10,.12,1.0]])
    if on>0:
        fr=int(t*15)/15;a=deform(a,(215,670,425,985),lambda ux,uy:((13*np.sin(fr*11+uy*6)+30*math.exp(-q*3)*math.sin(q*12))*(1-uy)*jan(ux,uy)*1.5,(12*math.sin(fr*13)-70*math.exp(-q*5)*math.cos(q*14))*(1-uy)*jan(ux,uy)*1.4));glow(a,300,860,560,(255,160,60),.22*fl(t)+.5*max(0,1-q/.8));b=a if on>=1 else cv2.addWeighted(a,on,b,1-on,0)
    b=sala(b,12,t,(30,300),(155,365));pulsa(b,12,-.05+.9*h+.15*math.sin(t*4),(0,1130,170,1500));glow(b,90,1300,330,(200,80,255),.20+.40*h)
    # Tito: susto, peito, olhos
    su=max(0,1-q/.9)**2*on;al=lp(t,ta,tr)*(1-on);b=deform(b,(430,430,1079,1060),lambda ux,uy:((-24*su)*jan(ux,uy),(20*su+5*math.sin(t*2))*jan(ux,uy)));b=vento(b,(700,440,945,600),t,5+10*su,0,2.);b=respira(b,(600,620,980,900),t,8,2.+2*on)
    for x,y in((768,596),(819,596)):palp(b,x,y,15,13,pc(t,(ta+.2,tE+.1,tac+1.1,tac+2.0)),pele(12,795,640))
    b=fecha(b,(765,630,812,660),12*(1-on)-6*su)
    # o riso: faiscas pulam para fora da rachadura
    R=random.Random(12)
    for i,k in enumerate(ri):
        u=(t-k)/.85
        if 0<u<1:
            for j in range(5):x=100+(60+45*j)*u*(1 if j%2 else -.25)+R.uniform(-16,16);y=1290-(120+R.uniform(0,90))*4*u*(1-u)*(1-.3*j/5)+40*u;px(b,x//5*5,y//5*5,int(14*(1-u))+5,(255,int(190+40*(j%2)),255))
            texto(b,'hi',150+(i%3)*75+20*u,1130-170*u-(i%2)*40,(240,196,255),.55+.25*u,min(1,(1-u)*2.5),22) if i%2==0 else None
    # a luz sai da rachadura, sobe em espiral e chega ao pavio
    for i in range(34):
        u=(t-tap+.25-.012*i)/max(.3,tac-tap+.25)
        if 0<u<1 and on<1:
            an=u*13;r=170*(1-u)**.7;X=100+(300-100)*ez(u*1.3)+r*math.cos(an);Y=1290-(1290-970)*ez(u)+.35*r*math.sin(an);px(b,X//5*5,Y//5*5,int(16*(1-i/40)),(255,int(226-i*3),255))
    if on>0:
        for i in range(30):
            u=(t*.28+i/30)%1;an=u*12+t*1.5;r=120*(1-.45*u);X=300+r*math.cos(an);Y=1010-430*u;k=math.sin(math.pi*u)
            if math.sin(an)>-.35:px(b,X//5*5,Y//5*5,int(6+8*k),tuple(int(v*(.4+.6*k)) for v in(240,150,255)))
        faisca(b,300,950,q,40,2,(255,220,120),620)
    if 0<=q<.14:b=cv2.add(b,np.full_like(b,1)*np.uint8([int(v*(1-q/.14)) for v in(95,58,22)]))
    poeira(b,t,26);s=sac(q,14,.35)
    if t<tE-.1:e=lp(t,tl,tr);return cam(b,230+30*e,1230-20*e,1.85-.10*e+.04*t,0,0)
    if t<tac:e=ez((t-tE+.1)/.5);return cam(b,260+90*e,1210-220*e,1.85-.25*e)
    if t<ts+.75:e=ez(q/.45);return cam(b,350+190*e,990-170*e,1.6-.55*e+.02*q,0,s)
    e=ez((t-ts-.75)/.9);return cam(b,540+140*e,820-110*e,1.06+.34*e+.03*(t-ts))
# ---- 13. Verdade ou mentira?
def c13(t):
    tv,to,tm,tc,te,ti=w(13,'verdade'),w(13,'ou'),w(13,'mentira'),w(13,'Comenta'),w(13,'melhores'),w(13,'ideias');T=DU[13];K=(tv,tm,tc,ti);F=(T-1.15,T-.85,T-.55);ex=bate(t,K,.5)+bate(t,F,.3);b=semch13().copy()
    def fx(y):
        r=np.full(y.shape,-.15+.10*math.sin(t*2.4),np.float32)
        for k in K+F:
            q=t-k
            if 0<=q<1.2:r+=1.3*np.exp(-((y-(1480-700*q))/90.)**2)*(1-q/1.2)
        return r
    pulsa(b,13,0,(240,880,640,1510),fx);janneve(b,13,t,(418,165,662,520));b=pano2(b,294,392,366,580,t,5);b=pano2(b,716,392,792,580,t,5,1.4);glow(b,470,1000,330,(190,80,255),.14+.35*ex)
    chamag(b,570,992,32,.05+.1*math.sin(t*3),t,7,3);glow(b,572,990,190,(255,160,70),.42*fl(t));b=respira(b,(590,920,740,1060),t,5,1.9);b=deform(b,(600,895,680,960),lambda ux,uy:(4*math.sin(t*1.2)*jan(ux,uy),(-5+4*math.sin(t*1.5))*jan(ux,uy)))
    subir(b,480,1080,70,t,26,480,k=.5);poeira(b,t,44);e=ez((t-tc+.4)/1.2);s=sum(sac(t-k,8,.25) for k in F)
    b=cam(b,560-20*e,900-50*e,(1.75-.07*t)*(1-e)+(1.03+.02*max(0,t-tc))*e,0,s)
    # as duas escolhas
    sai=lp(t,tc-.3,tc-.1);lv=lp(t,tv-.06,tv+.1);lm=lp(t,tm-.06,tm+.1)
    if lv>0 and sai<1:
        b[:700]=(b[:700]*(1-(.5*lv*(1-sai))*np.linspace(1,0,700)[:,None,None])).astype(np.uint8)
        texto(b,'VERDADE',540,265,Y2 if lm<.5 else (150,132,90),1+.35*max(0,1-(t-tv+.06)/.16),(1-sai)*min(1,lv*2),34)
        if t>to:texto(b,'OU',540,375,CL,1,(1-sai),18)
        if lm>0:texto(b,'MENTIRA',540+3*math.sin(t*40)*max(0,1-(t-tm)),490,(255,120,170),1+.35*max(0,1-(t-tm+.06)/.16),(1-sai)*min(1,lm*2),34)
    ideia(b,t,tc);r=T-t;return esc(b,max(0,r/.45)) if r<.45 else b
@guarda
def semch13():return semchama(A3(13),552,975,590,1003)
CE={i:globals()[f'c{i}'] for i in range(1,14)}
def quadro(k,t):
    fr=np.ascontiguousarray(CE[k](t)).copy()
    if k in(9,) and t<.25:fr=esc(fr,t/.25)
    if k in(4,8) and DU[k]-t<.2:fr=esc(fr,max(0,(DU[k]-t)/.2))
    tela.legenda(fr,CAP[k],t,CORES);return fr
if __name__=='__main__':
    if sys.argv[1]=='foto':
        L=[a.split(':') for a in sys.argv[3:]];r=[cv2.resize(quadro(int(k),float(t) if float(t)>=0 else DU[int(k)]+float(t)),(432,768),interpolation=cv2.INTER_AREA) for k,t in L];n=5
        while len(r)%n:r.append(np.zeros_like(r[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)])[...,::-1])
    elif sys.argv[1]=='dur':print(DU,sum(DU.values()));[print(k,[(p,round(x,2)) for p,x in zip(FA_[k].split(),WT[k])]) for k in FA_]
    elif sys.argv[1]=='cortes':
        L=[]
        for n in POL:
            c,m=CT(n);x,y,ww,hh=cv2.boundingRect(m);o=np.full((H,W,3),(0,190,0),np.uint8);o[m>0]=c[...,:3][m>0];o=o[y:y+hh,x:x+ww];z=min(420/ww,560/hh);o=cv2.resize(o,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);q=np.zeros((570,430,3),np.uint8);q[:o.shape[0],:o.shape[1]]=o;cv2.putText(q,n,(5,560),0,.8,(255,255,0),2);L.append(q)
        while len(L)%7:L.append(np.zeros((570,430,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+7]) for i in range(0,len(L),7)])[...,::-1])
    elif sys.argv[1]=='fundos':
        L=[cv2.resize(x(),(432,768),interpolation=cv2.INTER_AREA) for x in(f1,f2,f3,f4,f5,f7,f8,f10,f12,fcorre)];cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[:5]),np.hstack(L[5:])])[...,::-1])
    else:
        for k in map(int,sys.argv[1:]):
            o=f'{EP}c{k:02d}.mp4';p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
            for i in range(round(DU[k]*30)):p.stdin.write(quadro(k,i/30).tobytes())
            p.stdin.close();assert p.wait()==0;os.replace(o+'.tmp.mp4',o);print(k,DU[k],flush=True)
