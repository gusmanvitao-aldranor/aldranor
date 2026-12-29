"""Aldranor, episodio 4: O pao. Animado cena por cena pelo Claude."""
import sys;_arg=sys.argv[:];sys.argv=['x']
from ferr import *
sys.argv=_arg;EP='/home/claude/ep4m/';usa(EP,'/home/claude/aldranor/entrada/ep04/')
R_=json.load(open('/home/claude/aldranor/episodios/ep04/roteiro.json'))['cenas'];FA_={i:c['fala'] for i,c in enumerate(R_,1)}
TP=json.load(open(EP+'voz/tempos.json'))
PRE={1:.35,2:.35,3:.3,4:.3,5:.45,6:.35,7:.35,8:.35,9:.45,10:.35,11:.35,12:.4,13:.45};POS={1:.7,2:.9,3:.9,4:.9,5:.9,6:1.0,7:1.1,8:1.3,9:1.0,10:1.0,11:1.2,12:1.2,13:1.6}
WT={k:[PRE[k]+x for x in VZ.casa(FA_[k],TP[str(k)]['w'])] for k in FA_};DU={k:round((PRE[k]+TP[str(k)]['d']+POS[k])*30)/30 for k in FA_}
def w(k,p,n=0):
    l=[i for i,x in enumerate(FA_[k].split()) if VZ.limpo(x)==VZ.limpo(p)];return WT[k][l[n]]
CAP={}
for k,f in FA_.items():
    q=VZ.quebra(f);CAP[k]=[(WT[k][a],WT[k][q[j+1][0]] if j+1<len(q) else PRE[k]+TP[str(k)]['d']+.3,tx) for j,(a,tx) in enumerate(q)]
O2,A2,Y2,X2=(255,176,72),(128,186,255),(255,220,120),(214,150,255)
CORES={**{x:O2 for x in('Íria','Bento')},**{x:A2 for x in('Noro','Tito')},**{x:X2 for x in('batidas','Três','batia','rachadura','sombra','vivo','trono')},**{x:Y2 for x in('prato','túnel','caçador','atrás','pegadas','farelo','pão','macio','comida','quente','seis','cinco','antigo','entendeu','palpite','melhores','sumiu')}}
POL={
'prato1':(1,[[(55,1165),(75,1125),(150,1095),(260,1078),(420,1078),(540,1095),(630,1125),(664,1155),(662,1185),(640,1215),(580,1250),(480,1275),(360,1286),(230,1275),(120,1245),(70,1210)]]),
'p2a':(2,[[(328,845),(340,800),(385,778),(415,785),(415,815),(390,850),(355,868),(332,865)]]),
'p2b':(2,[[(188,965),(203,945),(228,943),(231,965),(212,983),(195,980)]]),
'p2c':(2,[[(628,1030),(645,995),(675,985),(686,1005),(668,1032),(645,1044)]]),
'iria3':(3,[[(8,1385),(45,1230),(35,1180),(35,1090),(60,1030),(90,996),(140,994),(180,1015),(185,1060),(170,1105),(178,1180),(188,1250),(200,1390),(160,1412),(60,1412)]]),
'noro3':(3,[[(862,1375),(880,1230),(885,1150),(872,1130),(895,1080),(880,1040),(880,995),(930,978),(985,990),(1005,1040),(995,1070),(1035,1110),(1035,1150),(1045,1230),(1068,1370),(1010,1412),(885,1412)]]),
'tito4':(4,[[(20,1050),(80,950),(180,900),(260,880),(320,840),(430,810),(500,770),(490,700),(455,660),(465,625),(500,600),(560,605),(565,670),(600,660),(575,620),(575,575),(620,540),(690,508),(760,530),(765,570),(755,600),(765,635),(755,680),(720,690),(745,740),(735,870),(800,860),(880,800),(940,780),(945,800),(890,850),(840,920),(740,960),(770,1030),(775,1160),(765,1210),(820,1225),(820,1250),(700,1285),(690,1180),(670,1080),(620,1100),(550,1210),(520,1260),(500,1330),(545,1370),(530,1400),(385,1380),(420,1300),(425,1210),(470,1150),(360,1170),(340,1200),(180,1225),(90,1160),(80,1110),(140,1060)]]),
'tito5':(5,[[(605,1220),(630,1180),(690,1130),(665,1080),(662,1030),(685,1030),(700,1060),(745,1080),(765,1040),(735,1035),(720,990),(730,955),(790,950),(815,985),(822,970),(862,970),(860,1020),(890,1070),(980,1140),(980,1175),(890,1225),(888,1262),(835,1262),(845,1210),(800,1170),(775,1215),(755,1270),(698,1262),(730,1200),(700,1160),(640,1195)]]),
'tito6':(6,[[(560,690),(590,600),(700,548),(800,565),(830,630),(845,600),(890,575),(960,600),(965,690),(1000,640),(1040,572),(1080,575),(1080,1475),(940,1460),(870,1400),(800,1390),(610,1385),(605,1330),(690,1290),(650,1230),(600,1200),(590,1110),(570,1120),(528,1080),(545,980),(600,910),(660,860),(690,800),(640,790),(610,740),(580,740)]]),
'mao7':(7,[[(460,920),(465,800),(505,660),(680,488),(920,490),(918,390),(1000,322),(1080,265),(1080,770),(1015,735),(960,810),(850,860),(720,920),(560,970),(525,960),(520,920),(545,820),(520,860),(500,920),(475,930)]]),
'far7':(7,[[(462,965),(466,935),(490,922),(518,928),(518,965),(495,978),(470,975)]]),
'tito9':(9,[[(640,1115),(645,1092),(700,1100),(755,1040),(770,1000),(800,985),(785,930),(800,895),(850,885),(890,910),(890,950),(905,930),(950,940),(975,905),(998,910),(960,1000),(965,1080),(1030,1110),(1025,1140),(960,1130),(1000,1170),(1050,1195),(1040,1230),(980,1285),(920,1300),(880,1300),(875,1368),(825,1368),(820,1300),(800,1220),(780,1225),(760,1230),(758,1290),(700,1350),(675,1330),(700,1270),(690,1210),(750,1130),(665,1140)]]),
'prato9':(9,[[(76,1145),(100,1132),(150,1127),(200,1133),(217,1148),(205,1170),(150,1184),(95,1175)]]),
'tito10':(10,[[(0,560),(20,490),(140,470),(150,420),(290,420),(400,470),(430,560),(490,620),(480,740),(440,770),(468,850),(445,900),(440,935),(540,945),(560,1010),(640,1050),(645,1100),(700,1140),(710,1220),(780,1310),(790,1420),(870,1560),(0,1560)]]),
'som10':(10,[[(670,870),(700,820),(695,740),(720,710),(780,690),(820,640),(885,600),(900,545),(945,525),(985,550),(1002,600),(1002,810),(980,850),(955,900),(950,935),(880,962),(830,950),(825,1000),(770,1000),(780,930),(740,925),(740,890),(690,885)]]),
'tito11':(11,[[(0,1340),(90,1250),(100,1190),(200,1090),(270,930),(255,870),(235,780),(280,740),(340,770),(385,610),(430,565),(395,680),(430,650),(500,615),(600,620),(650,700),(645,790),(600,820),(570,870),(720,900),(722,970),(690,1015),(660,1085),(740,1120),(745,1200),(715,1310),(690,1400),(745,1440),(740,1475),(565,1470),(400,1475),(240,1430),(0,1440)]]),
'pao11':(11,[[(536,945),(545,910),(580,885),(630,874),(690,885),(720,920),(718,955),(690,950),(655,990),(620,968),(575,975),(545,965)]]),
'som13':(13,[[(445,1045),(480,1010),(500,960),(515,920),(545,900),(572,920),(580,960),(600,985),(622,1040),(610,1068),(588,1070),(585,1110),(555,1125),(552,1160),(526,1160),(525,1125),(485,1115),(480,1095),(450,1080)]]),
}
def CT(n):
    if n in('tito5','som10') and ('ct',n) not in S:
        f=np.zeros((H,W),np.uint8)
        if n=='tito5':
            for q in ([(684,1042),(700,1058),(738,1078),(735,1088),(705,1122),(690,1128),(680,1110),(674,1070)],[(700,1150),(745,1110),(752,1125),(735,1190),(722,1180)],[(862,1020),(895,1078),(905,1100),(850,1060),(852,1040)]):cv2.fillPoly(f,[np.int32(q)],1)
        else:f[:,996:]=1
        r=corta(n,*POL[n],fora=f>0)
        if n=='tito5':cv2.line(r[0],(683,1041),(745,1086),(196,200,230,255),3)
        return r
    return corta(n,*POL[n])
def FU(nm,n,qs,poly=()):
    def m():
        l=[CT(q)[1] for q in qs]
        for p in poly:z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[np.int32(p)],255);l.append(z)
        return l
    return limpo_(nm,n,m() if ('lp',nm) not in S else [])
def tri(v,n):v=np.asarray(v)%(2*n);return np.where(v<n,v,2*n-1-v)
def grao(mask,f,g=None):
    "mistura f em g so dentro da mascara, com borda macia"
    k=cv2.GaussianBlur(mask.astype(np.float32),(0,0),4)[...,None];return (g*(1-k)+f*k).astype(np.uint8)
# ---- luz da rachadura
def rach(n,box,a=None):
    if ('rc',n) not in S:
        a=A3(n) if a is None else a;p=a.astype(np.float32);m=np.clip((np.minimum(p[...,0]+20,p[...,2])-p[...,1]-45)/110,0,1);m=np.maximum(m,(p.min(2)>150)*1.);o=np.zeros((H,W),np.float32);x0,y0,x1,y1=box;o[y0:y1,x0:x1]=m[y0:y1,x0:x1];S[('rc',n)]=(cv2.GaussianBlur(o,(0,0),7)[...,None],box)
    return S[('rc',n)]
def pulsa(b,n,k,box=None,a=None):
    "k menor que 0 apaga a luz da rachadura, maior que 0 acende"
    m,(x0,y0,x1,y1)=rach(n,box,a) if ('rc',n) not in S else S[('rc',n)];p=b[y0:y1,x0:x1];q=m[y0:y1,x0:x1]
    p[:]=np.clip(p*(1+(np.float32((.88,1.22,.62))*k if k<0 else k*.25)*q).clip(0)+(q*max(0,k))*np.float32((95,45,120)),0,255).astype(np.uint8)
def bate(t,ts,d=.42):return sum(max(0,1-(t-q)/d)**1.6 for q in ts if t>=q)
def mascj(n,box):
    "vidro da janela: azul dentro da caixa"
    if ('mj',n) not in S:
        a=A3(n).astype(int);x0,y0,x1,y1=box;r=a[y0:y1,x0:x1];m=((r[...,2]-r[...,0]>38)&(r[...,2]>70)).astype(np.uint8);m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8)),cv2.MORPH_OPEN,np.ones((13,13),np.uint8));S[('mj',n)]=(m>0,box)
    return S[('mj',n)]
def janneve(b,n,t,box=None):
    m,(x0,y0,x1,y1)=mascj(n,box);r=b[y0:y1,x0:x1];c=r.copy();R=random.Random(n);h,ww=c.shape[:2]
    for i in range(60):
        v=R.uniform(60,150);x=int((R.uniform(0,ww)-t*v*.35)%ww)//5*5;y=int((R.uniform(0,h)+t*v)%h)//5*5;s=R.choice([5,5,8]);c[y:y+s,x:x+s]=(205,222,255)
    r[m]=c[m]
def pano2(b,x0,y0,x1,y1,t,a=8,s=0):return deform(b,(x0,y0,x1,y1),lambda ux,uy:(a*np.sin(2.1*t+s+uy*4)*uy*np.clip(1-uy,0,.25)*4*np.sin(np.pi*ux)**.5,0*ux))
def poeira(b,t,n=34,c=(190,170,240),sd=3):
    R=random.Random(sd)
    for i in range(n):
        x=(R.uniform(0,W)+22*math.sin(t*R.uniform(.4,1.1)+i))%W;y=(R.uniform(0,1450)-t*R.uniform(8,30))%1450;k=.15+.5*abs(math.sin(t*1.3+i));s=R.choice([5,6,8]);X,Y=int(x//2*2),int(y//2*2);p=b[Y:Y+s,X:X+s]
        if p.size:p[:]=np.uint8(p*(1-k)+np.array(c)*k)
def subir(b,x,y,larg,t,n=26,alt=420,c=(214,140,255),sd=4,k=1.):
    "faiscas de luz subindo da rachadura"
    R=random.Random(sd)
    for i in range(n):
        u=(t*R.uniform(.35,.8)+i/n)%1
        if R.random()<k:px(b,(x+R.uniform(-larg,larg)+30*u*math.sin(i+t*2))//6*6,(y-alt*u)//6*6,R.choice([6,8,10]),tuple(int(v*(1-.55*u)) for v in c))
def fumaca(b,x,y,t,k=1.,alt=230,n=2,s=15):
    "vapor do pao quente"
    z=b.copy()
    for j in range(n):
        for i in range(26):
            u=(i/26+t*.16)%1;X=x+(j-(n-1)/2)*36+(10+34*u)*math.sin(u*6+t*2.2+j*.7);Y=y-alt*u;r=int(s*(.6+.9*math.sin(math.pi*u)));cv2.rectangle(z,(int(X)//5*5-r//2,int(Y)//5*5-r//2),(int(X)//5*5+r//2,int(Y)//5*5+r//2),(236,214,235),-1)
    cv2.addWeighted(z,.42*k,b,1-.42*k,0,b)
def som_chao(b,x,y,rx,ry,k=.55):
    x0,x1,y0,y1=max(0,int(x-rx)),min(W,int(x+rx)),max(0,int(y-ry)),min(H,int(y+ry))
    if x1<=x0 or y1<=y0:return
    Y,X=np.mgrid[y0:y1,x0:x1];m=(np.clip(1.2-np.hypot((X-x)/rx,(Y-y)/ry),0,.6)/.6*k)[...,None];b[y0:y1,x0:x1]=(b[y0:y1,x0:x1]*(1-m)).astype(np.uint8)
# ---- 1. De quem era aquele prato?
def c1(t):
    f=FU('1',1,['prato1']);b=f.copy();tg,te,tp=w(1,'guerra'),w(1,'Então'),w(1,'prato');K=(.08,tp,tp+.42);h=bate(t,K)
    janneve(b,1,t,(420,40,665,560));b=pano2(b,262,285,352,505,t);b=pano2(b,728,285,818,505,t,8,1.6)
    ac=lp(t,te,tp);pulsa(b,1,-.62+.45*ac+1.2*h+.12*math.sin(t*3),(430,890,850,1400));glow(b,680,1160,420,(150,60,255),.12+.5*h+.15*ac)
    # o prato treme quando a pedra bate embaixo dele
    q=max(0,t-tp);tr=sum(math.exp(-(t-k)*4.2)*(t>=k) for k in K);c=CT('prato1')[0];up=sum(38*4*u*(1-u) for u in [(t-k)/.24 for k in K] if 0<u<1)+6*abs(math.sin(t*38))*tr
    som_chao(b,360,1262,330,40,.5);b=camada(b,c,3*math.sin(t*31)*tr,-up,1,360,1180,3.4*math.sin(t*34)*tr)
    if t<tp:
        s=1-.55*(1-lp(t,tp-.12,tp+.03));m=np.clip((np.arange(H)-1010)/90,0,1)[:,None,None]*(1-s);b=(b*(1-m)).astype(np.uint8)
    else:glow(b,360,1170,420,(255,170,110),.55*max(0,1-q/.5)+.10)
    for k in K:po(b,t-k,1290,26,(150,120,200))
    poeira(b,t);subir(b,690,1180,90,t,18,360,k=.3+.6*ac)
    e=ez((t-te+.15)/(tp-te));s_=sum(sac(t-k,16,.35) for k in K)
    if t<te-.15:return cam(b,540,640-20*t,1.42-.05*t,0,s_)
    return cam(b,540-120*e+0*q,600+560*e,1.26+.42*e+.05*q,s_*.4,s_)
# ---- 2. Tres batidas
PD=(('p2a',371,825,86,1.,-9),('p2b',209,963,46,.8,7),('p2c',657,1015,72,.9,11))
def c2(t):
    f=FU('2',2,['p2a','p2b','p2c']);b=f.copy();tb,t3=w(2,'batidas'),w(2,'Três');tm=w(2,'mesma');K=[.05,t3,t3+.46,t3+.92];U=[tm+.05];h=bate(t,K+U)
    quie=lp(t,t3+1.25,t3+1.6)*(1-lp(t,tm-.02,tm+.05));pulsa(b,2,-.30-.35*quie+1.25*h+.10*math.sin(t*4)+.25*lp(t,tb-.1,tb+.2)*(t<t3),(0,380,1080,1420));b=esc(b,.92-.22*quie+.10*min(1,h))
    for x,y,r in ((830,560,300),(620,830,340),(330,1040,360),(80,1270,300)):glow(b,x,y,r,(160,60,255),.10+.55*h)
    for i,(n,x,y,ch,z,rot) in enumerate(PD): # pedras quicam a cada batida
        up=0;g=0
        for j,k in enumerate(K+U):
            u=(t-k-.02*i)/(.40+.05*i)
            if 0<u<1:up+=(150+55*i+30*j)*4*u*(1-u)*(1 if j else .6);g+=rot*5*u*(1 if j%2 else -1)
        som_chao(b,x,y+ch+18,52*z,17*z,.5*(1-min(.7,up/300)));b=camada(b,CT(n)[0],0,ch-up,1,x,y,g)
    R=random.Random(12) # cascalho
    for i in range(34):
        x=R.uniform(60,1000);y0=1300-.95*x+R.uniform(-120,160);v=R.uniform(260,620);d=R.uniform(-90,90);s=R.choice([8,10,14]);Y=y0;X=x
        for k in K+U:
            u=t-k
            if 0<u<2*v/1500:Y=y0-v*u+750*u*u;X=x+d*u
        px(b,X//4*4,Y//4*4,s,(120,84,190));px(b,X//4*4,Y//4*4,s//2,(214,170,255))
    for k in K+U:
        po(b,t-k,1010,30,(150,110,210))
        if 0<=t-k<.07:b=cv2.add(b,np.full_like(b,44))
    subir(b,560,900,380,t,30,420,k=.35+.5*(1-quie));s=sum(sac(t-k,26,.36) for k in K+U)
    e=ez((t-.2)/(t3-.5));z=1.62-.30*e+.10*sum(lp(t,k,k+.07)*(1-lp(t,k+.1,k+.4)) for k in K[1:])+.32*lp(t,t3+1.2,DU[2]);b=cam(b,800-330*e-60*lp(t,t3+1.2,DU[2]),470+400*e+70*lp(t,t3+1.2,DU[2]),z,s*.6,s)
    a=1-lp(t,t3-.3,t3-.08)
    if a>0:placa(b,[],t,-1);b[:620]=(b[:620]*(1-.35*a*np.linspace(1,0,620)[:,None,None])).astype(np.uint8);cen(b,tt('EPISÓDIO','px700',34,CL,3),540,210,a);cen(b,tt('4','ps',56,Y2,3),540,345-(20 if t<.12 else 0),a)
    return b
# ---- 3. Um culpa o outro
def rosto(n):
    if ('rs',n) not in S:
        x0,y0=(620,18) if n=='noro' else (150,34);q=A3(12)[y0:y0+318,x0:x0+318];S[('rs',n)]=cv2.resize(q,(232,232),interpolation=cv2.INTER_AREA)
    return S[('rs',n)]
def acusa(b,x,y,n,t,t0,t1,cor,lado):
    "balao com o rosto de quem e acusado, cavando"
    if not t0<t<t1:return
    q=t-t0;z=(1.14 if q<.07 else 1)*(1-lp(t,t1-.1,t1));l=int(124*z);y=int(y+5*math.sin(t*4))
    if l<20:return
    for d,c in ((13,(16,8,28)),(7,cor)):
        cv2.rectangle(b,(x-l-d+14,y-l-d),(x+l+d-14,y+l+d),c,-1);cv2.rectangle(b,(x-l-d,y-l-d+14),(x+l+d,y+l+d-14),c,-1)
        for i in range(3):cv2.rectangle(b,(x+lado*(50+i*16)-20+i*4-d//2,y+l+i*15-2),(x+lado*(50+i*16)+20-i*4+d//2,y+l+i*15+15+d//2),c,-1)
    m=2*l-16;im=cv2.resize(rosto(n),(m,m),interpolation=0);dy=int(10*abs(math.sin(t*8)));im=np.vstack([im[dy:],np.repeat(im[-1:],dy,0)]) if dy else im;im=im.copy()
    R=random.Random(4);h=int(m*.80);im[h:]=(64,38,40);im[h:h+6]=(120,76,62) # monte de terra
    for i in range(16):
        u=(t*1.7+i/16)%1;X=int(m*.5+(R.uniform(-1,1))*m*.42*u);Y=int(h-R.uniform(60,150)*4*u*(1-u)*.8);im[max(0,Y):Y+9,max(0,X):X+9]=(150,98,74)
    b[y-m//2:y-m//2+m,x-m//2:x-m//2+m]=im
def c3(t):
    f=FU('3',3,['iria3','noro3']);b=f.copy();a=A3(3);n1,n2,i2,tn,tc,te=w(3,'Noro'),w(3,'Noro',1),w(3,'Íria',1),w(3,'ninguém'),w(3,'coragem'),w(3,'entrar');K=(tc,te,te+.42);tr=sum(math.exp(-(t-k)*6)*(t>=k) for k in K);med=lp(t,tc-.02,tc+.2)
    flama(b,f,103,760,866,36,t,1,9);flama(b,f,982,757,866,36,t,5,9);kf=1-.45*med*abs(math.sin(t*9));glow(b,103,820,330,(255,130,40),.42*fl(t)*kf);glow(b,982,820,330,(40,120,255),.5*fl(t,3)*kf)
    b=pano2(b,60,425,200,745,t,9);b=pano2(b,878,425,1020,745,t,9,1.7)
    if tr>.02: # algo empurra a porta por dentro
        b=deform(b,(270,410,810,1262),lambda ux,uy:(9*tr*math.sin(t*46)*np.sin(np.pi*uy)*np.sin(np.pi*ux),-5*tr*np.sin(np.pi*ux)*np.sin(np.pi*uy)));b=deform(b,(440,945,640,1045),lambda ux,uy:(0*ux,-15*abs(math.sin(t*26))*tr*np.clip(uy*2,0,1)*np.sin(np.pi*ux)))
    if t>tc:
        ks=.55*tr+.18*med
        for y in range(470,1250,60):glow(b,540,y,46,(170,80,255),ks*1.1)
        glow(b,540,1262,300,(150,60,255),ks)
    def gente(nm,x,yb,s,rec,ol,box,capa,cor):
        c=respc(CT(nm)[0],box,t,5,2.2,s);c=deform(c,capa,lambda ux,uy:(10*np.sin(t*2.6+uy*4+s)*uy*np.sin(np.pi*uy)*np.sin(np.pi*ux),0*ux))
        for ex,ey in ol:palp(c,ex,ey,9,9,pc(t,(.7+s,2.2+s,3.6)),cor)
        return c
    ci=gente('iria3',100,1405,0,0,[(146,1058)],(50,1100,190,1260),(8,1150,110,1400),(236,164,134));cn=gente('noro3',965,1405,1,0,[(909,1049),(934,1050)],(880,1090,1010,1240),(985,1150,1075,1390),(196,128,108))
    ra=14*med+8*tr;fa=5*abs(math.sin(t*9)) if t<n2-.1 else 0;fb=5*abs(math.sin(t*9)) if n2-.1<t<tn-.2 else 0;tm=2*math.sin(t*44)*med
    av=lp(t,n1-.1,n1+.12)*(1-lp(t,n2,n2+.2));bv=lp(t,i2-.1,i2+.12)*(1-lp(t,tn,tn+.2))
    som_chao(b,100,1405,110,20,.4);som_chao(b,962,1408,110,20,.4);b=camada(b,ci,14*av-ra+tm+12,-fa-4*tr,1,100,1405,-3.2*av+3*med);b=camada(b,cn,-14*bv+ra-tm-6,-fb-4*tr,1,962,1405,3.2*bv-3*med)
    R=random.Random(3) # neve cai do arco quando a porta bate
    for k in K:
        q=t-k
        if 0<q<1.1:
            for i in range(44):
                x=R.uniform(230,850);y=500-190*math.sin(math.pi*(x-230)/620)+R.uniform(-10,20)+R.uniform(30,120)*q+700*q*q
                if y<1290:px(b,x//6*6,y//6*6,R.choice([8,12,16]),(214,222,255))
    neve(b,t,60,210,-50);s=sum(sac(t-k,17,.3) for k in K)
    if t<n2-.12:b=cam(b,235+10*av,1130-10*t,2.22+.05*t);acusa(b,745,470,'noro',t,n1-.06,n2-.12,(255,150,50),-1);return b
    if t<tn-.32:b=cam(b,845-10*bv,1110-10*(t-n2),2.22+.05*(t-n2));acusa(b,330,470,'iria',t,i2-.06,tn-.32,(90,150,255),1);return b
    e=ez((t-tn+.32)/1.2);return cam(b,540,930-20*e,1.32-.31*e+.03*lp(t,tc,DU[3]),s*.5,s)
# ---- 4. Cacador nao foge
def f4():
    if 'f4' not in S:
        f=FU('4',4,['tito4']).copy();m=cv2.dilate(CT('tito4')[1],np.ones((21,21),np.uint8))>0;m[:480]=False;m[1000:]=False;m[:,:560]=False;g=f.copy();g[:,:850]=f[:,230:];f=grao(m,g,f);a=A3(4);y=np.arange(H)[:,None].repeat(W,1);x=np.arange(W)[None,:].repeat(H,0);m2=cv2.dilate(CT('tito4')[1],np.ones((21,21),np.uint8))>0;m2[:985]=False;m2[1400:]=False;m2[:,:365]=False;g=np.where((y<1235)[...,None],a[y,800+tri(x-800,180)],a[y,560+tri(x-560,130)]);S['f4']=grao(m2,g,f)
    return S['f4']
def anda4(t,ph,pas=1.):
    c=CT('tito4')[0];s=math.sin(ph)*pas
    c=deform(c,(372,1090,600,1410),lambda ux,uy:(-34*s*uy**1.2*np.clip(uy*5,0,1),16*max(0,-s)*uy))
    c=deform(c,(640,1030,860,1300),lambda ux,uy:(34*s*uy**1.2*np.clip(uy*5,0,1),16*max(0,s)*uy))
    c=deform(c,(0,780,470,1240),lambda ux,uy:(9*np.sin(t*5-ux*5)*(1-ux)*np.clip(ux*8,0,1),20*np.sin(t*5.2-ux*6)*(1-ux)*np.clip(ux*8,0,1)*np.sin(np.pi*np.clip(uy,.05,.95))))
    return deform(c,(560,495,720,660),lambda ux,uy:(6*np.sin(t*4+uy*4)*(1-ux)*np.sin(np.pi*uy),0*ux))
def c4(t):
    f=f4();b=f.copy();tc,te,tb,tv,ta=w(4,'caçador'),w(4,'E'),w(4,'barulho'),w(4,'Vai'),w(4,'atrás');K=(tb,tb+.34);h=bate(t,K,.5);tr=sum(math.exp(-(t-k)*6)*(t>=k) for k in K)
    for i,(x,y,r) in enumerate(((95,515,170),(250,658,130),(396,608,80),(353,738,70))):glow(b,x,y,r,(50,130,255),.42*fl(t,i))
    viv=max(h,.45*lp(t,tv-.1,ta));glow(b,882,400,230,(170,70,255),1.0*viv);glow(b,882,420,90,(220,150,255),.9*viv);par=lp(t,tb-.1,tb+.12);vai=max(0,min(1,(t-tv+.05)/(DU[4]-tv)))**1.25
    an=1-par if t<tv-.05 else 1;ph=t*7.2 if t<tv else tv*7.2+(t-tv)*15;c=anda4(t,ph,an*(1 if t<tv else 1.25))
    x=(-150+118*(t/tb) if t<tb else -32)*1.;x=x-14*tr+0*par;sc=(1-vai)**1.5*.9+.10;dx=x+295*vai+110*math.sin(math.pi*vai);dy=-850*ez(vai**.85)-9*abs(math.sin(ph))*an*sc
    b2=cam(b,540-26*lp(t,0,tb),960,1.05);som_chao(b2,620+dx,1385+dy+9*abs(math.sin(ph))*an*sc,240*sc,26*sc+2,.45);b=camada(b2,c,dx,dy,sc,620,1380,1.6*math.sin(ph)*an+2.5*vai-2*tr)
    if t>tv:
        R=random.Random(5)
        for i in range(30):
            u=((t-tv)*1.9+i/30)%1;px(b,(600+dx-R.uniform(0,220)*u*sc)//4*4,(1375+dy-R.uniform(20,150)*4*u*(1-u)*sc)//4*4,max(4,int(R.choice([6,10,14])*sc)),(206,216,255))
    if t<tb+.6:puf(b,785+x,668,t,1.7,.3,.9,-.3,46)
    neve(b,t,80,260,-120);s=sum(sac(t-k,15,.35) for k in K)
    if t<tc-.1:return cam(b,640+x*.6,640,2.05-.06*t,0,0)
    if t<te+.35:e=ez((t-tc+.1)/.25);return cam(b,640+x*.6-70*e,640+330*e,2.0-.85*e)
    if t<tb-.12:return cam(b,560,945,1.15+.03*(t-te))
    if t<tv-.1:return cam(b,760+x*.4,590,1.9+.06*(t-tb),s*.6,s) # rosto e castelo no mesmo quadro
    e=ez((t-tv+.1)/1.3);return cam(b,700+180*e,760-370*e,1.35+1.05*e,0,0)
# ---- 5. Nao tinha tunel
def f5():
    if 'f5' not in S:
        f=FU('5',5,['tito5'],[[(600,1225),(680,1130),(660,1025),(690,1025),(755,1080),(755,1210),(700,1200),(625,1235)]]).copy();a=A3(5);m=cv2.dilate(CT('tito5')[1],np.ones((25,25),np.uint8))>0;cv2_=np.zeros((H,W),np.uint8);cv2.fillPoly(cv2_,[np.int32([(595,1235),(700,1120),(670,1020),(700,1025),(760,1080),(760,1215),(700,1205),(625,1235)])],1);m|=cv2_>0
        g=f.copy();X=np.arange(W);sx=np.where(X>=590,400+tri(X-590,185),X);g[1100:1300]=a[1100:1300][:,sx];m1=m.copy();m1[:1100]=False;o=grao(m1,g,f)
        g=o.copy();g[1240:1315]=a[1320:1395];m2=np.zeros((H,W),bool);m2[1250:1308,850:1080]=True;o=grao(m2,g,o);m3=m.copy();m3[1100:]=False;y=np.arange(H)[:,None].repeat(W,1);x=np.arange(W)[None,:].repeat(H,0);g=np.uint8(a[np.where(y>938,938-tri(y-938,60),y),x]*np.clip(1-(y-938)/400.,.6,1)[...,None]);S['f5']=grao(m3,g,o)
    return S['f5']
def c5(t):
    b=f5().copy();te,ta,tp,tn,tz=w(5,'entrou'),w(5,'arco'),w(5,'procurando'),w(5,'Não'),w(5,'nenhum');janneve(b,5,t,(225,260,440,805));b=pano2(b,128,505,190,685,t,6);b=pano2(b,490,520,550,690,t,6,1.4)
    pulsa(b,5,-.25+.22*math.sin(t*2.6)+.9*bate(t,(tz,),.6),(170,1020,420,1260));glow(b,380,1130,170,(160,60,255),.22+.06*math.sin(t*2.6))
    lu=.5+.5*math.sin(t*.9);cv=np.zeros((H//8,W//8),np.uint8);cv2.fillPoly(cv,[np.int32([(48,48),(54,46),(106,118),(110,150),(78,150)])],255);cv=cv2.resize(cv2.GaussianBlur(cv,(0,0),5),(W,H));b=cv2.add(b,cv2.merge([cv2.convertScaleAbs(cv,alpha=v*(.35+.25*lu)) for v in (.18,.30,.62)]))
    # ele entra pela direita, devagar
    pos=np.interp(t,[0,ta+.2,tp+.35,tn-.2,tn+.3],[330,150,95,10,0]);vel=1-lp(t,tn-.1,tn+.2);ph=t*6.0;c=CT('tito5')[0];s=math.sin(ph)*vel
    c=deform(c,(690,1160,792,1285),lambda ux,uy:(-15*s*uy,9*max(0,s)*uy*np.sin(np.pi*ux)));c=deform(c,(826,1165,900,1280),lambda ux,uy:(15*s*uy,9*max(0,-s)*uy*np.sin(np.pi*ux)));c=deform(c,(850,1080,1000,1240),lambda ux,uy:(6*np.sin(t*3.4+ux*4)*ux,9*np.sin(t*3.4-ux*4)*ux*np.sin(np.pi*uy)))
    olha=0 if t<tp else 7*math.sin((t-tp)*3.3)*(1-lp(t,tn,tn+.3));baixa=lp(t,tz-.05,tz+.5)
    som_chao(b,800+pos,1262,130,16,.55);b=camada(b,c,pos,-4*abs(math.sin(ph))*vel+7*baixa,1,800,1250,olha*.5+1.2*s-2.2*baixa)
    if vel>.2:po(b,(t*1.9)%1*.9,1275,5,(110,96,190))
    poeira(b,t,46,(150,180,255));neve_=0
    if t<tp-.1:e=lp(t,0,tp);return cam(b,900-90*e,1060,1.95-.18*e)
    if t<tn-.12:q=t-tp;return cam(b,690+130*math.sin(q*3.0),1090-40*math.sin(q*2),1.72) # o olhar procura pelos cantos
    e=ez((t-tn+.12)/1.1);k=lp(t,tz-.05,DU[5]);return cam(b,690-150*e-14*k,1060-120*e+60*k,1.72-.70*e+.07*k,0,sac(t-tz,9,.3))
# ---- 6. Pegadas
PG=[(447,1335,75,82),(340,1200,55,62),(405,1092,45,45),(337,1012,36,33),(369,955,28,24),(325,914,24,16),(352,882,20,14),(342,843,18,12),(362,812,14,10),(350,790,12,8)]
def f6():
    if 'f6' not in S:
        a=A3(6);g=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(np.float32);l=[]
        for x,y,rx,ry in PG:
            x0,x1,y0,y1=x-rx,x+rx,y-ry,y+ry;r=g[y0:y1,x0:x1];m=(r<np.median(r)*.80).astype(np.uint8)
            if rx>25:m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
            l.append((x0,y0,x1,y1,cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None]))
        S['f6']=l
    return S['f6']
def acende6(b,ks,c=(190,110,255)):
    for (x0,y0,x1,y1,m),k in zip(f6(),ks):
        if k>0:p=b[y0:y1,x0:x1];p[:]=np.clip(p*(1-.55*m*k)+m*k*np.float32(c)*.95,0,255).astype(np.uint8);glow(b,(x0+x1)/2,(y0+y1)/2,int((x1-x0)*1.5)//8*8+8,c,.30*k)
def vulto(b,q,k,ph,flip=False,cor=(38,14,66)):
    "sombra de quem ja passou por ali; q vai de 0 (perto) a 1 (trono)"
    if k<=0:return b
    if 'vt' not in S:
        m=CT('som13')[1][890:1170,435:632];g=A3(13)[890:1170,435:632].astype(np.float32);S['vt']=np.dstack([np.clip(g*np.float32((1.0,.8,1.05))+np.float32((6,0,14)),0,255).astype(np.uint8),cv2.erode(m,np.ones((5,5),np.uint8))])
    y=1420-(1420-775)*(1-(1-q)**1.7);z=np.interp(y,[775,1420],[.34,2.0]);x=np.interp(y,[775,900,1000,1100,1200,1420],[352,344,350,372,375,430])+10*z*math.sin(ph)
    a=S['vt'];a=a[:,::-1] if flip else a;a=cv2.resize(a,None,fx=z,fy=z,interpolation=0);cola(b,a,x-a.shape[1]/2,y-a.shape[0]-abs(math.sin(ph))*8*z,k);return b
def c6(t):
    a=A3(6);b=a.copy();tp,tu,tal,ti,tt_,tv,tm=w(6,'pegadas'),w(6,'caminho'),w(6,'alguém'),w(6,'ia'),w(6,'trono'),w(6,'voltava'),w(6,'Muitas')
    janneve(b,6,t,(325,75,520,490));b=pano2(b,238,275,298,425,t,6);b=pano2(b,558,275,618,425,t,6,1.3);pulsa(b,6,.25*math.sin(t*3)+.6*bate(t,(tt_,tm),.6),(340,640,480,780))
    n=len(PG);ks=[]
    for i in range(n):
        k=max(0,1-abs(t-(tp-.05+.05*i))/.5)*.8;u=lp(t,tal+(tt_+.1-tal)*i/n,tal+(tt_+.1-tal)*i/n+.08)*(1-lp(t,tt_+.2+.03*i,tt_+.6));v=(lp(t,tv+.06*(n-i)-.1,tv+.06*(n-i))*(1-lp(t,tv+.06*(n-i)+.35,tv+.06*(n-i)+.6)));ks.append(max(k,u,v,(.45+.45*math.sin(t*13+i*1.9))*lp(t,tm-.1,tm+.2)))
    acende6(b,ks);qa=(t-tal+.1)/(tt_+.35-tal)
    if 0<qa<1:b=vulto(b,qa,.86*min(1,qa*8)*min(1,(1-qa)*8),t*9)
    qb=(t-tv+.05)/.95
    if 0<qb<1:b=vulto(b,1-qb,.86*min(1,qb*8)*min(1,(1-qb)*6),t*11,True)
    if t>tm-.05:
        for j in range(3):
            q=((t-tm)*.55+.12+j*.34)%1;b=vulto(b,q if j%2 else 1-q,.62*lp(t,tm-.05,tm+.25)*min(1,q*7)*min(1,(1-q)*7),t*10+j,bool(j%2))
    if t>tal: # Tito continua na frente dos vultos
        m=CT('tito6')[1]>0;b[m]=a[m]
    b=respira(b,(660,700,1060,1200),t,8,1.9);b=deform(b,(560,545,850,760),lambda ux,uy:(6*np.sin(t*2.2+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(uy<.65),0*ux));pt=(5+0*t)*math.sin(t*3.2);b=deform(b,(515,960,640,1130),lambda ux,uy:(pt*uy*np.sin(np.pi*ux)*np.sin(np.pi*uy)*2,1.4*pt*uy*np.sin(np.pi*ux)))
    poeira(b,t,40,(200,180,250))
    if t<tu-.1:return cam(b,440+20*t,1230-40*t,1.85-.05*t)
    if t<tal-.1:e=lp(t,tu-.1,tal);return cam(b,600+50*e,1090-100*e,1.42-.16*e)
    if t<tv-.1:e=lp(t,tal-.1,tt_+.25);return cam(b,400+20*e,1120-460*e,1.45+.75*e)
    e=ez((t-tv+.1)/.7);return cam(b,420+120*e,660+290*e,2.2-1.14*e+.06*lp(t,tm,DU[6]),0,sac(t-tm,8,.3))
# ---- 7. Farelo
def f7():
    if 'f7' not in S:
        f=FU('7',7,['mao7','far7']).copy();a=A3(7);m=cv2.dilate(cv2.max(CT('mao7')[1],CT('far7')[1]),np.ones((25,25),np.uint8));cv2.fillPoly(m,[np.int32([(560,480),(1080,700),(1080,985),(560,985),(470,900),(480,800)])],255);m[985:]=0;m[:270]=0;cv2.fillPoly(m,[np.int32([(478,980),(534,980),(530,1022),(490,1026)])],255)
        y=np.arange(H)[:,None];x=np.arange(W)[None,:];g=a[1012+tri(y-270,130),565+tri(x-460,150)] if False else a[(1012+tri(y-270,150)).repeat(W,1),(842+tri(x-460,62)).repeat(H,0)]
        # laje: junta escura que continua a do desenho
        cv2.polylines(g,[np.int32([(700,470),(860,700),(1080,790)])],False,(18,6,48),16);o=grao(m>0,g,f)
        pts=np.float32([(590,470),(575,520),(600,585),(560,650),(585,730),(535,800),(548,880),(508,950),(514,1000),(498,1030)]);c=np.zeros((H//6,W//6),np.uint8);cv2.polylines(c,[np.int32(pts/6)],False,255,1);d=cv2.resize(cv2.distanceTransform(255-c,cv2.DIST_L2,5),(W,H),interpolation=0)*6
        v=np.zeros((H,W),bool);v[478:1026]=True;v&=m>0;k=np.exp(-np.clip(d-20,0,None)/64)[...,None];o2=np.clip(o*(1-.45*k)+k*np.float32((175,45,240))*.80,0,255);ru=cv2.resize(np.random.default_rng(5).normal(0,1,(H//12,W//12)).astype(np.float32),(W,H),interpolation=0)*3.5;d=d+ru;o2[(d>15)&(d<=30)]=(238,120,255);o2[(d>15)&(d<=22)]=(252,196,255);o2[d<=15]=(38,10,88);o2[d<=8]=(20,4,54);S['f7']=np.where(v[...,None],o2,o).astype(np.uint8)
        pr=np.zeros((H,W),np.uint8);cv2.fillPoly(pr,[np.int32([(0,270),(180,275),(330,300),(450,350),(530,420),(562,480),(556,560),(520,640),(430,730),(400,760),(320,840),(200,890),(0,915)])],1);q=S['f7'];q[pr>0]=np.where((cv2.dilate(CT('mao7')[1],np.ones((9,9),np.uint8))[pr>0]>0)[:,None],q[pr>0],a[pr>0])
    return S['f7']
def c7(t):
    f=f7();tf,tp,tv,tl,tr,ta,tm=w(7,'fim'),w(7,'prato'),w(7,'vazio'),w(7,'lado'),w(7,'farelo'),w(7,'Ainda'),w(7,'macio');b=f.copy();K=(.1,tv+.2);h=bate(t,(tv+.1,tm+.1),.6)
    pulsa(b,7,-.10+.20*math.sin(t*2.4)+.8*h,(150,0,1080,1300),f);glow(b,700,350,420,(160,60,255),.12+.05*math.sin(t*2.4)+.3*h)
    q=(t-tp+.3)/1.1 # a luz corre pela borda do prato vazio
    if 0<q<1:an=-2.0+2.6*q;glow(b,110+440*math.cos(an),560+275*math.sin(an),110,(255,200,220),1.1*math.sin(math.pi*q))
    for i,(x,y,r) in enumerate(((360,882,80),(268,950,60),(334,1020,90),(174,1015,50))):glow(b,x,y,r,(255,190,110),.75*max(0,1-abs(t-(tr+.07*i))/.45))
    # a mao chega, pega um farelo e aperta
    e=ez((t-tl+.25)/(tr+.25-tl));pg=tr+.30;up=lp(t,pg+.1,pg+.75);ap=0
    for k in (tm+.02,tm+.42,tm+.84):ap+=math.sin(math.pi*min(1,max(0,(t-k)/.32)))
    dx=560*(1-e)+18*up+3*math.sin(t*2.1)*up;dy=-150*(1-e)-34*math.sin(math.pi*e)*(e<1)-92*up+4*math.sin(t*1.7)*up;fx,fy=(18*up+3*math.sin(t*2.1)*up,-92*up+4*math.sin(t*1.7)*up) if t>pg else (0,0)
    if up>0:som_chao(b,492,985,40,12,.45*up)
    fa=CT('far7')[0];M=np.float32([[1-.24*ap,0,490*.24*ap+fx],[0,1+.20*ap,-950*.20*ap+fy]]);hd=CT('mao7')[0];hd=deform(hd,(520,800,740,985),lambda ux,uy:(11*ap*(1-ux)*np.sin(np.pi*uy)*np.sin(np.pi*np.clip(ux,.03,1)),0*ux));hd=deform(hd,(452,800,560,935),lambda ux,uy:(-9*ap*uy*np.sin(np.pi*ux),0*ux))
    som_chao(b,760+dx,1000,250,34,.30*e);b=mostra(b,fa,M);b=camada(b,hd,dx,dy,1,900,600,-7*(1-e)+1.0*math.sin(t*1.9)*up)
    if t>tm:
        R=random.Random(6)
        for i in range(16):
            u=(t-tm-.05*i)
            if 0<u<.7:px(b,(490+fx+R.uniform(-26,26)+R.uniform(-40,40)*u)//5*5,(975+fy+900*u*u)//5*5,R.choice([5,8,10]),(255,214,160))
        glow(b,490+fx,950+fy,150,(255,190,110),.55*lp(t,tm,tm+.2))
    poeira(b,t,24,(220,160,255));s=0
    if t<tl-.1:u=lp(t,0,tp+.3);return cam(b,560-260*u,520+30*u,1.12+.36*u+.02*t)
    u=ez((t-tl+.1)/.7);v=ez((t-ta+.1)/.6);return cam(b,300+90*u+100*v,550+330*u-20*v,1.50-.10*u+.65*v+.05*max(0,t-tm),0,0)
# ---- 8. E entendeu
OL=((427,703,62,50,451,727),(676,664,68,58,656,704))
def f8():
    if 'f8' not in S:
        a=A3(8);f=a.copy();r=[]
        for x,y,rx,ry,pxx,py in OL:
            m=np.zeros((H,W),np.uint8);cv2.ellipse(m,(pxx,py),(28,28),0,0,360,255,-1);p=a.astype(int);br=((p.min(2)>165)&(p[...,2]>200));z=np.zeros((H,W),np.uint8);cv2.ellipse(z,(x,y),(rx+4,ry+6),0,0,360,1,-1);ho=((p[...,0]<150)&(p[...,2]<120)&(m>0));pu=cv2.morphologyEx(ho.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((17,17),np.uint8));pu=cv2.dilate(pu,np.ones((3,3),np.uint8));eb=(z>0)&(br|(pu>0));eb=cv2.morphologyEx(eb.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
            f[(eb>0)&(cv2.dilate(pu,np.ones((9,9),np.uint8))>0)]=(214,186,250);r.append((np.dstack([a,pu*255]),eb>0,pxx,py))
        S['f8']=(f,r)
    return S['f8']
def c8(t):
    f,r=f8();to,tp,td,tr,tch_,te=w(8,'olhou'),w(8,'prato'),w(8,'Depois'),w(8,'rachadura'),w(8,'chão'),w(8,'entendeu')
    if tp-.05<=t<td-.12: # corte: o que ele ve primeiro
        q=t-tp+.05;b=f7().copy();pulsa(b,7,.2*math.sin(t*3),(150,0,1080,1300),f7());glow(b,130,560,420,(255,150,100),.25+.3*max(0,1-q/.4));poeira(b,t,20,(220,160,255));return cam(b,250+20*q,600,1.55+.16*q,sac(q,7,.2))
    if tr-.05<=t<w(8,'E')-.10: # corte: a rachadura
        q=t-tr+.05;b=c2_base(t,q);return cam(b,430+60*q,960-60*q,1.35+.30*q,sac(q,10,.25),sac(q,10,.25))
    b=f.copy();en=lp(t,te-.05,te+.14);hb=bate(t,(te,te+.75,te+1.5),.5)
    ox=np.interp(t,[0,to-.05,to+.08,td-.1,td+.05,tr-.1,te-.1,te],[18,18,-26,-26,6,30,0,0]);oy=np.interp(t,[0,to-.05,to+.08,td,tr-.1,te-.1,te],[-34,-34,4,4,8,6,-14])
    for (c,m,x,y) in r: # pupilas passeiam e encolhem de susto
        z=1-.26*en;l=cv2.warpAffine(c,np.float32([[z,0,x*(1-z)+ox+1.5*math.sin(t*31)*en],[0,z,y*(1-z)+oy]]),(W,H),flags=0);k=(l[...,3]>90)&m;b[k]=l[...,:3][k]
        if en>0:glow(b,x+ox,y+oy+4,34,(200,80,255),.22*en+.30*hb)
    bl=pc(t,(.42,td+.12,te-.22));palp(b,427,703,64,54,bl,(244,130,118));palp(b,676,664,70,62,bl,(248,138,118))
    bo=.55*(1-en) # boca quase fechada; abre quando entende
    b=deform(b,(490,860,700,985),lambda ux,uy:(0*ux,(uy-.5)*46*bo*np.sin(np.pi*ux)*np.sin(np.pi*uy)*1.7-7*en*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(uy-.4)*3))
    b=deform(b,(300,520,800,625),lambda ux,uy:(0*ux,13*en*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
    b=deform(b,(40,0,1040,560),lambda ux,uy:(8*np.sin(t*2+uy*5+ux*2)*np.sin(np.pi*ux)*np.sin(np.pi*uy),4*np.sin(t*1.6+ux*5)*np.sin(np.pi*ux)*np.sin(np.pi*uy)));b=respira(b,(0,1000,1080,1550),t,11,2.2+0*en)
    glow(b,560,1250,900,(170,60,255),.10+.05*math.sin(t*2.6)+.30*hb+.10*en);subir(b,540,1500,460,t,26,900,k=.5)
    if en>0:
        v=np.clip(np.hypot((np.arange(W)[None,::4]-560)/560,(np.arange(H)[::4,None]-700)/700),0,1.5);v=cv2.resize((1-.80*en*np.clip(v-.42,0,1)).astype(np.float32),(W,H));b=(b*v[...,None]).astype(np.uint8)
    e=ez((t-te+.05)/.35);return cam(b,550,760-70*e,1.04+.035*t*(1-e)+.42*e+.07*max(0,t-te),2*math.sin(t*37)*en*max(0,1-(t-te)),sac(t-te,10,.3))
def c2_base(t,q):
    b=FU('2',2,['p2a','p2b','p2c']).copy()
    if ('rc',2) not in S:rach(2,(0,380,1080,1420))
    h=bate(q,(.05,.6),.45);pulsa(b,2,-.1+1.0*h);subir(b,560,900,380,t,34,420,k=.8);po(b,q-.05,1010,24,(150,110,210))
    for n,x,y,ch,z,rot in PD:b=camada(b,CT(n)[0],0,ch-24*abs(math.sin(q*22))*max(0,1-q/.6),1,x,y,0)
    return b
# ---- 9. Estava vivo
def raios(b,t,k):
    if 'ra' not in S:
        Y,X=np.mgrid[0:115:1,0:135:1].astype(np.float32);X=X*8-540;Y=Y*8-905;S['ra']=(np.arctan2(X,-Y),np.clip(1-np.hypot(X,Y)/1150,0,1)*np.clip(np.hypot(X,Y)/330-.4,0,1))
        m=np.ones((920,1080),np.uint8)*255;cv2.fillPoly(m,[np.int32([(375,900),(375,735),(420,735),(420,490),(445,490),(455,590),(540,445),(630,590),(640,490),(665,490),(665,735),(712,735),(712,900)])],0);S['rm']=m
    an,fa=S['ra'];g=np.zeros_like(an)
    for i,(f,v) in enumerate(((7,.5),(11,-.7),(17,.35))):g+=np.clip(np.sin(an*f+t*v*2+i),0,1)**5
    g=np.clip(g,0,1)*fa*255*k;g=cv2.resize(np.clip(g,0,255).astype(np.uint8),(1080,920),interpolation=0);g=cv2.min(g,S['rm']);b[:920]=cv2.add(b[:920],cv2.merge([cv2.convertScaleAbs(g,alpha=v) for v in (.62,.24,.85)]))
def f9():
    if 'f9' not in S:
        f=FU('9',9,['tito9','prato9']).copy();a=A3(9);m=cv2.dilate(CT('tito9')[1],np.ones((21,21),np.uint8))>0;m1=m.copy();m1[1008:]=False;f=grao(m1,a[:,::-1],f);m2=m.copy();m2[:1008]=False;m2[1300:]=False;y=np.arange(H)[:,None].repeat(W,1);x=np.arange(W)[None,:].repeat(H,0);g=a[1180+tri(y-1008,100),20+tri(x-600,80)];f=grao(m2,g,f);S['f9']=f
    return S['f9']
def c9(t):
    b=f9().copy();tb,te,tv,ta,tc=w(9,'batia'),w(9,'embaixo'),w(9,'vivo'),w(9,'alguém'),w(9,'comida');janneve(b,9,t,(420,40,665,560));b=pano2(b,262,285,352,505,t,8);b=pano2(b,728,285,818,505,t,8,1.6)
    K=[tb+.02,tb+.24,te,te+.22,tv+.04,tv+.26,tv+1.0,tv+1.22,tv+2.0,tv+2.22];K=[k for k in K if k<DU[9]];h=min(1.3,bate(t,K,.36));ex=lp(t,tv-.02,tv+.12) # bate como coracao
    b=esc(b,.50+.12*h*(1-ex)+.46*ex);pulsa(b,9,-.55+.7*h*(1-ex)+.60*ex+.45*h*ex+.05*math.sin(t*5),(90,890,690,1400));raios(b,t,.10+.35*h+.55*ex);glow(b,540,930,560,(170,70,255),.12+.35*h+.30*ex)
    if t<tb+.9 or True: # alguma coisa se mexe la embaixo e corta a luz
        for t0 in (te+.1,tv+.75):
            u=(t-t0)/.95
            if 0<u<1:
                y=1380-470*u;m=S[('rc',9)][0][...,0];band=np.exp(-((np.arange(H)-y)/62.)**2)[:,None]*np.clip(m,0,1);b[880:1400]=(b[880:1400]*(1-np.float32((.80,.96,.62))*band[880:1400,:,None])).astype(np.uint8)
    # Tito recua aos tropecos; o prato pula
    r1=lp(t,te,te+.3);r2=ex;r3=lp(t,tv+.3,tv+.75);tr=sum(math.exp(-(t-k)*7)*(t>=k) for k in K);dx=-120+40*r1+70*r2+34*r3;dy=-46+16*r1+26*r2+14*r3-46*math.sin(math.pi*min(1,max(0,(t-tv)/.3)));c=CT('tito9')[0]
    c=deform(c,(790,1060,1060,1310),lambda ux,uy:(12*np.sin(t*4+uy*4)*uy*np.sin(np.pi*np.clip(ux,.02,1)),-10*ex*np.sin(t*5+ux*4)*np.sin(np.pi*uy)*ux));ar=8*ex*math.sin(t*9)*max(0,1.6-(t-tv));c=deform(c,(630,1040,770,1150),lambda ux,uy:(0*ux,ar*(1-ux)*np.clip(uy*4,0,1)*np.clip((1-uy)*4,0,1)));c=deform(c,(940,1030,1040,1150),lambda ux,uy:(0*ux,-ar*ux*np.clip(uy*4,0,1)*np.clip((1-uy)*4,0,1)))
    b=camada(b,c,dx,dy,.94+.03*r2+.03*r3,850,1360,3.5*r2*(1-r3)-1*r3+1.0*math.sin(t*2))
    pz=lp(t,ta-.1,ta+.3);som_chao(b,146,1178,80,14,.5);b=camada(b,CT('prato9')[0],2*math.sin(t*40)*min(1,tr),-22*min(1.4,tr)*abs(math.sin(t*19)),1,146,1155,5*math.sin(t*33)*min(1,tr));glow(b,146,1150,240,(255,180,110),.42*pz+.35*max(0,1-abs(t-tc)/.4))
    for k in K:po(b,t-k,1290,10,(170,120,230))
    if 0<=t-tv<.09:b=cv2.add(b,np.full_like(b,90))
    subir(b,480,1130,260,t,40,900,k=.3+.7*ex);R=random.Random(2)
    if t>tv:
        for i in range(24):u=(t-tv)*R.uniform(.6,1.1)+R.uniform(-.2,0);px(b,R.uniform(0,W)//6*6,(-40+900*u*u)//6*6,R.choice([6,10,14]),(130,100,170))
    s=sac(t-tv,30,.55)+sum(sac(t-k,7,.2) for k in K if k!=tv+.04)
    if t<tv-.05:e=lp(t,.1,tv-.2);return cam(b,520,1010-40*e,1.52+.10*e,0,s)
    e=ez((t-tv+.05)/.3);g=ez((t-ta+.1)/1.1);return cam(b,520+20*e-250*g,970-130*e+280*g,1.62-.56*e+.95*g,s*.7,s)
# ---- 10. A sombra
def f10():
    if 'f10' not in S:
        f=FU('10b',10,['som10','tito10']).copy();a=A3(10);m=cv2.dilate(CT('som10')[1],np.ones((23,23),np.uint8))>0;m[:,1000:]=False;y=np.arange(H)[:,None].repeat(W,1);x=np.arange(W)[None,:].repeat(H,0)
        g=a[np.where(y>505,505-tri(y-505,60),y),x];g=np.clip(g*np.clip(1.05-(y-505)/420.,.35,1)[...,None],0,255).astype(np.uint8);m1=m.copy();m1[705:]=False;o=grao(m1,g,f)
        g=a[y,500+tri(x-672,165)];m2=m.copy();m2[:705]=False;o=grao(m2,g,o);m2=np.zeros((H,W),bool);m2[955:1046,745:957]=True;g=a[np.minimum(y+78,H-1),np.where(x>900,1800-x,x)];o=grao(m2,g,o);col=np.zeros((H,W),np.uint8);cv2.fillPoly(col,[np.int32([(1000,0),(1080,0),(1080,1190),(912,1150),(912,1062),(936,1060),(936,1008),(956,1004),(958,890),(978,850),(1000,848)])],255);o[col>0]=a[col>0];S['f10']=o;S['c10']=np.dstack([a,col])
    return S['f10'],S['c10']
def c10(t):
    f,col=f10();b=f.copy();to,tp,ts,tco,tat,tsu=w(10,'ouviu'),w(10,'passos'),w(10,'sombra'),w(10,'correu'),w(10,'atrás'),w(10,'sumiu');janneve(b,10,t,(175,30,310,440));bt=lp(t,.1,1)
    PS=[tp+.05+.24*i for i in range(12)];q=(t-ts+.05)/(tsu+.12-ts) # corre da esquerda e some na coluna
    if 0<q<1:
        x=-470+860*q**.92;ph=t*15;c=CT('som10')[0];c=deform(c,(660,560,900,1000),lambda ux,uy:(16*np.sin(t*13-ux*5)*(1-ux)*np.clip(ux*8,0,1),18*np.sin(t*12-ux*6+uy*2)*(1-ux)*np.clip(ux*8,0,1)*np.sin(np.pi*np.clip(uy,.03,.97))));c=deform(c,(750,890,850,1010),lambda ux,uy:(22*math.sin(ph)*uy*np.sin(np.pi*ux),0*ux));c=deform(c,(890,660,1000,825),lambda ux,uy:(9*math.sin(ph)*uy,0*ux))
        som_chao(b,840+x,985,130,18,.5);z=.90+.10*q;l=camada(b,c,x,-15*abs(math.sin(ph))-10*(1-q),z,840,1000,2*math.sin(ph));k=min(1,q*7);b=cv2.addWeighted(l,k,b,1-k,0) if k<1 else l
        for i in range(3):px(b,(720+x-30*i)//6*6,(980-20*abs(math.sin(ph+i)))//6*6,10,(120,110,190))
    b=cv2.add(cv2.multiply(b,255-cv2.merge([col[...,3]]*3),scale=1/255),cv2.multiply(col[...,:3],cv2.merge([col[...,3]]*3),scale=1/255))
    r=t-tsu # rodamoinho de poeira no lugar vazio
    if r>0:
        R=random.Random(7)
        for i in range(34):
            u=min(1,r/1.2);a=R.uniform(0,6.28)+r*4;d=R.uniform(10,120)*(.4+u);px(b,(935+math.cos(a)*d*.8)//6*6 if 935+math.cos(a)*d*.8<960 else -9,(950-110*u*R.random()+math.sin(a)*d*.22)//6*6,R.choice([6,8,12]),tuple(int(v*(1-.35*u)) for v in (170,160,250)))
    # Tito na frente: escuta, vira o olho, se inclina
    c=np.dstack([A3(10),CT('tito10')[1]]);sus=lp(t,tp-.02,tp+.12);ix=np.interp(t,[0,to-.1,tp,tp+.1,ts],[7,7,6,-1,-3])
    c=deform(c,(385,765,425,845),lambda ux,uy:(ix*np.sin(np.pi*ux)*np.sin(np.pi*uy),0*ux));palp(c,392,803,30,33,pc(t,(.45,to+.35,tsu+.45)),(244,126,112));c=deform(c,(0,420,490,760),lambda ux,uy:(8*np.sin(t*2.1+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy),0*ux));c=respc(c,(0,1000,800,1540),t,10,2.6)
    bo=1-sus;c=deform(c,(380,890,460,1000),lambda ux,uy:(0*ux,(uy-.5)*36*bo*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
    b=camada(b,c,-14+20*sus+16*lp(t,ts,tsu),-12*math.sin(math.pi*min(1,max(0,(t-tp)/.25))),1.0,250,1500,1.6*(1-sus)-1.2*lp(t,ts,tsu));poeira(b,t,30,(150,170,255));s=sum(sac(t-k,4,.15) for k in PS if k<tsu)
    if t<ts-.15:return cam(b,330,840,1.62+.10*t+.14*sus,sac(t-tp,8,.25),s)
    e=ez((t-ts+.15)/.8);g=ez((t-tsu)/1.1);return cam(b,330+330*e+130*g,840-40*e,1.85-.55*e+.42*g,0,s)
# ---- 11. Ainda quente
def f11():
    if 'f11' not in S:
        a=A3(11);f=FU('11',11,['tito11'],[[(620,880),(625,840),(650,770),(740,690),(785,690),(785,760),(725,800),(725,880)]]).copy();m=cv2.dilate(CT('tito11')[1],np.ones((21,21),np.uint8))>0;y=np.arange(H)[:,None].repeat(W,1);x=np.arange(W)[None,:].repeat(H,0)
        g=a[np.where(y>540,540-tri(y-540,70),y),x];g=np.where((x>=280)[...,None]&(x<558)[...,None],np.uint8(g*.7),g);m1=m.copy();m1[560:800,285:450]=True;m1[690:890,615:725]=True;m1[1000:]=False;m1[:,725:]=False;o=grao(m1,g,f);m1=np.zeros((H,W),bool);m1[685:892,727:792]=True;o=grao(m1,a[y,np.minimum(x+66,W-1)],o)
        g=a.copy();g[1008:1488,0:744]=cv2.resize(A3(3)[1266:1455,225:855],(744,480),interpolation=0);m2=m.copy();m2[:1010]=False;m2[1090:1480,0:150]=True;S['f11']=grao(m2,g,o)
    return S['f11']
def pao_neve():
    if 'pn' not in S:
        c=CT('pao11')[0].copy();a=c[868:958,532:724].copy();m=np.zeros(a.shape[:2],np.uint8);cv2.ellipse(m,(96,58),(93,52),0,0,360,255,-1);a[...,3]=cv2.min(a[...,3],m);S['pn']=a
    return S['pn']
def c11(t):
    tc,tp,ts,ta,tn,taq,tq=w(11,'correu'),w(11,'porta'),w(11,'Só'),w(11,'pão'),w(11,'neve'),w(11,'Ainda'),w(11,'quente')
    if t<ts-.12: # sai correndo pela porta
        f=f11();b=f.copy();flama(b,A3(11),83,440,560,36,t,1,9);glow(b,83,510,420,(255,130,40),.42*fl(t));b=pano2(b,58,135,190,465,t,8);q=min(1.25,t/(ts-.12));ph=t*14;c=anda4(t,ph,1.3);z=.20+.72*q**1.5;x=395+250*q**1.6;y=905+420*q**1.6
        M=cv2.getRotationMatrix2D((560,1390),2*math.sin(ph),z);M[:,2]+=(x-560,y-1390-26*z*abs(math.sin(ph)));l=c.copy();k=.25+.75*lp(q,.15,.6);l[...,:3]=esc(l[...,:3].copy(),k);som_chao(b,x+20,y,220*z,24*z,.5);b=mostra(b,l,M)
        R=random.Random(5)
        for i in range(26):u=(t*2.2+i/26)%1;px(b,(x-R.uniform(-60,200)*z*(.4+u))//6*6,(y-R.uniform(20,130)*z*4*u*(1-u))//6*6,R.choice([6,10,14]),(206,216,255)) if q>.35 else None
        neve(b,t,70,240,-110);return cam(b,410+90*q,640+130*q,1.75-.30*q,0,5*math.sin(ph))
    if t<taq-.12: # o pao caido, com as pegadas indo embora
        q=t-ts+.12;b=f11().copy();a=pao_neve();qu=0;x,y=742,1106;fall=0
        for i,(X,Y) in enumerate(((940,1012),(925,1080),(880,1112),(915,1165),(840,1225),(885,1295))):glow(b,X,Y,90,(60,90,255),.25*max(0,1-abs(q-.9+.11*i)/.4))
        glow(b,x+4,y+40,230,(255,150,60),.42+.06*math.sin(t*4));som_chao(b,x+4,y+84,105,20,.55);cola(b,a,x-96,y);R=random.Random(9)
        for i in range(64):X=x-112+i*3.5;px(b,X//6*6,(y+74+9*math.sin(i*.55)+R.uniform(-5,12))//6*6,R.choice([12,18,24]),((176,178,255),(126,122,246),(206,196,255),(98,90,226))[R.randrange(4)])
        fumaca(b,x,y+4,t,.9,210);neve(b,t,34,170,-60,8);e=lp(t,ts-.12,tn);g=lp(t,tn-.05,taq);return cam(b,900-110*e+60*g,1040+70*e-40*g,2.35-.10*e-.35*g,sac(q,6,.2))
    q=t-taq+.12;b=A3(11).copy();s=b.copy();flama(b,s,83,440,560,36,t,1,9);glow(b,83,510,420,(255,130,40),.42*fl(t));b=pano2(b,58,135,190,465,t,8)
    b=deform(b,(605,685,800,882),lambda ux,uy:(11*np.sin(t*3.2+uy*7)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(1-uy*.5),6*np.sin(t*2.1+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy)));None
    b=respira(b,(250,880,560,1250),t,9,2.1);b=deform(b,(390,600,650,790),lambda ux,uy:(6*np.sin(t*2.2+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(uy<.7),0*ux));b=deform(b,(0,900,330,1450),lambda ux,uy:(12*np.sin(t*2.4+uy*4)*np.sin(np.pi*uy)*(1-ux)*np.clip(ux*6,0,1),0*ux))
    pa=5*math.sin(t*2.3);b=deform(b,(510,850,740,1030),lambda ux,uy:(0*ux,pa*np.sin(np.pi*ux)*np.sin(np.pi*uy)));palp(b,541,801,15,12,pc(t,(taq+.35,tq+.9)),(236,156,120));palp(b,584,801,13,12,pc(t,(taq+.35,tq+.9)),(236,156,120))
    k=lp(t,tq-.1,tq+.25);hb=bate(t,(tq+.05,tq+.8,tq+1.5),.5);glow(b,630,920,330,(255,150,60),.18+.22*k+.35*hb);glow(b,560,820,150,(255,170,90),.20*k)
    neve(b,t,70,200,-70);e=ez((t-tq-.35)/1.3);return cam(b,610-30*e,890+70*e,2.05+.10*q-1.0*e)
# ---- 12. Faltam cinco
CEL=[(0,0,525,525),(525,0,1080,525),(0,525,525,1042),(525,525,1080,1042),(0,1042,525,1920),(525,1042,1080,1920)]
OLH=[[(270,233,25,18),(365,232,25,18)],[(746,217,24,17),(838,217,24,17)],[(257,708,23,18),(332,708,23,18)],[(751,728,22,20),(828,728,22,20)],[(259,1224,24,23),(338,1224,24,23)],[(756,1224,24,23),(837,1224,24,23)]]
PEL=[(250,176,142),(214,132,104),(238,146,108),(244,150,122),(250,170,138),(252,176,144)]
def mapa12(k):
    m=np.zeros((H//4,W//4),np.float32)
    for (x0,y0,x1,y1),v in zip(CEL,k):m[y0//4:y1//4,x0//4:x1//4]=v
    m[252:261,49:97]=k[4];return cv2.resize(cv2.GaussianBlur(m,(0,0),1.6),(W,H))[...,None]
def c12(t):
    tan,tmo,te,ts,tg,tt_,tf,tc=w(12,'antigo'),w(12,'moradores'),w(12,'E'),w(12,'seis'),w(12,'guerra'),w(12,'Tito'),w(12,'Faltam'),w(12,'cinco')
    if t<te-.12: # o tempo passa sobre as pegadas: dias e noites
        a=A3(6);b=a.copy();vel=lp(t,.3,tan+.3);T=t*(1+2.2*vel);n=.5+.5*math.sin(T*3.0);janneve(b,6,T*2.2,(325,75,520,490));b=pano2(b,238,275,298,425,T,8);b=pano2(b,558,275,618,425,T,8,1.3)
        dia=np.clip(n-.45,0,.55)/.55*vel;b=cv2.transform(b,np.float32([[1+.42*dia,.10*dia,0],[.05*dia,1+.22*dia,0],[0,0,1-.18*dia]]));m,(x0,y0,x1,y1)=mascj(6,None);r=b[y0:y1,x0:x1];r[m]=np.uint8(r[m]*(1-.55*dia)+np.float32((255,196,120))*.55*dia)
        for j in range(2):
            q=(T*.40+j*.5)%1;b=vulto(b,q if j%2 else 1-q,(.50+.25*vel)*min(1,q*7)*min(1,(1-q)*7),T*8+j,bool(j%2))
        acende6(b,[(.30+.30*math.sin(T*6+i*1.3))*vel for i in range(len(PG))]);
        g=cv2.cvtColor(b,cv2.COLOR_RGB2GRAY);sp=np.float32((1.10,.90,.92));k=.45*vel;b=(b*(1-k)+(g[...,None]*sp)*k).clip(0,255).astype(np.uint8);poeira(b,T,70,(220,196,220));return cam(b,400,900-70*t/te,1.75-.0*t+.03*t) if True else b
    b=A3(12).copy();L=[];t6=[ts-.55+.17*i for i in range(6)];so=lp(t,tt_-.12,tt_+.12);fo=lp(t,tf-.1,tf+.15);fim=lp(t,tc+.35,DU[12])
    for i in (0,1,2,3,4,5):
        k=.10+.90*lp(t,t6[i],t6[i]+.08)+.55*max(0,1-abs(t-t6[i]-.08)/.18)*(t>t6[i])
        if i==3:k*=1-.86*fo
        else:k*=1-.78*so*(1-fo)
        L.append(k*(1-.05*math.sin(t*7+i*2)))
    olh=[0,1.15,.45,.0,.8,1.4]
    for i,(x0,y0,x1,y1) in enumerate(CEL):
        X=(x0+x1)//2;yb=(y0+460,)[0];b=respira(b,(X-190,y0+330,X+190,min(y0+512,1540)),t,5,1.9,i*1.1)
        if i!=3 and t>tc: # os cinco se vigiam com o canto do olho
            g=9*math.sin(math.pi*min(1,max(0,(t-tc-.12*((i*2)%5))/1.1)))*(1 if i%2==0 else -1)
        elif i==3 and t>tt_:g=5*math.sin((t-tt_)*3.4)
        else:g=0
        for x,y,rx,ry in OLH[i]:
            if abs(g)>.3:b=deform(b,(x-rx,y-ry,x+rx,y+ry),lambda ux,uy:(-g*np.sin(np.pi*ux)**.7*np.sin(np.pi*uy)**.5,0*ux))
            palp(b,x,y,rx,ry,pc(t,(t6[i]+.75,tg+.2+.13*i,tf+.25+.07*i)),PEL[i])
    m_=mapa12(L);b=np.clip(b*m_+np.float32((13,4,44))*np.clip(1-m_,0,1),0,255).astype(np.uint8)
    for i,(x0,y0,x1,y1) in enumerate(CEL):
        if 0<t-t6[i]<.4:glow(b,(x0+x1)//2,y0+240,330,(255,140,50) if i%2==0 else (60,130,255),.7*(1-(t-t6[i])/.4))
    if so>fo:glow(b,790,760,380,(70,120,255),.25*(so-fo))
    if t>tc:glow(b,540,1560,900,(150,60,255),.28*lp(t,tc,tc+.5)+.05*math.sin(t*4));subir(b,540,1540,520,t,30,1200,k=.7)
    fagulha(b,t,(200,170,255),20,-30);z=1.0+.02*(t-te);s=sac(t-tc,12,.35)
    return cam(b,540+230*so*(1-fo),810-40*so*(1-fo),1.0+.05*lp(t,te,tg)*(1-so)+.78*so*(1-fo)+.05*fo*lp(t,tc,DU[12]),s*.5,s)
# ---- 13. Quem esta levando o pao?
def f13():
    if 'f13' not in S:
        f=FU('13',13,['som13']).copy();a=A3(13);m=cv2.dilate(CT('som13')[1],np.ones((21,21),np.uint8))>0;m[1125:1172,470:612]=True;m[:905]=False;y=np.arange(H)[:,None].repeat(W,1);x=np.arange(W)[None,:].repeat(H,0);g=np.where((x<540)[...,None],a[y,np.clip(x-120,0,W-1)],a[y,np.clip(x+100,0,W-1)]);k=(.8-.15*np.exp(-((x-540)/60.)**2))[...,None];S['f13']=grao(m,(g*k).astype(np.uint8),f)
        p=a.astype(int);r,g_,bb=p[...,0],p[...,1],p[...,2];q=(((r>200)&(g_>80)&(bb<120))|((bb>200)&(g_>120)&(r<100))).astype(np.uint8);q[:470]=0;q[960:]=0;q[:,430:640]=0;q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8));n,lb,st,_=cv2.connectedComponentsWithStats(q);S['j13']=[(x-4,y-4,ww+8,h+8,x<540) for x,y,ww,h,ar in st[1:] if ar>150]
    return S['f13']
def c13(t):
    b=f13().copy();tl,tp,tc,tm=w(13,'levando'),w(13,'pão'),w(13,'Comenta'),w(13,'melhores');dk=0
    for i,(x,y,ww,h,o) in enumerate(S['j13']): # as casas se apagam, uma a uma, de perto para longe
        t0=tp+.05+.75*abs(1-abs(x+ww/2-540)/540)+.05*(i%3);k=lp(t,t0,t0+.08)*(1-lp(t,tm+.02*i,tm+.3+.02*i));dk+=k
        if k>0:apaga(b,x,y,ww,h,k)
        glow(b,x+ww/2,y+h/2,int(max(ww,h)*2.2)//8*8+8,(255,130,40) if o else (50,130,255),.42*(1-k)*fl(t,i))
    d=dk/max(1,len(S['j13']));b=esc(b,1-.34*d) if d>0 else b
    b=deform(b,(0,0,1080,320),lambda ux,uy:(14*np.sin(t*.6+uy*6)*np.sin(np.pi*uy)*np.clip((np.hypot(ux*1080-657,uy*320-88)-85)/60,0,1)*np.clip(ux*12,0,1)*np.clip((1-ux)*12,0,1),0*ux))
    hb=bate(t,(tp,tp+.8,tp+1.6,tp+2.4,tp+3.2,tp+4.0),.6);glow(b,587,438,250,(180,80,255),.25+.55*hb+.25*d);glow(b,587,438,60,(240,170,255),.5+.8*hb)
    pa=lp(t,tp-.05,tp+.1)*(1-lp(t,tp+1.15,tp+1.35));an=1-pa;av=min(t,tp)+max(0,t-tp-1.25);z=1.12-.055*av;ph=av*7.0;c=CT('som13')[0];c=deform(c,(440,980,560,1130),lambda ux,uy:(9*np.sin(t*4.4-ux*4+uy*3)*(1-ux)*np.clip(ux*8,0,1),8*np.sin(t*4-ux*5)*(1-ux)*np.sin(np.pi*np.clip(uy,.03,.97))));c=deform(c,(550,980,628,1075),lambda ux,uy:(6*math.sin(ph if an>.5 else t*3)*uy*np.sin(np.pi*np.clip(uy,0,.9)),0*ux))
    x=4*math.sin(ph/2)*an;y=22-15*av-7*abs(math.sin(ph/2))*an;som_chao(b,540+x,1158+22-15*av,80*z,12,.5);b=camada(b,c,x,y,z,540,1158,1.6*math.sin(ph/2)*an)
    for i in range(8): # pegadas que ficam na neve
        u=i*.45
        if u<av:yy=1200-15*u+14;zz=1.12-.055*u;xx=540+(13 if i%2 else -13)*zz;cv2.ellipse(b,(int(xx),int(yy-0)),(int(9*zz),int(4*zz)),0,0,360,(52,34,120),-1) if yy>1160+22-15*av else None
    neve(b,t,90,230,-80);e=ez((t-.1)/(tc-.1));b=cam(b,540,1010-110*e,2.15-1.05*e-.010*max(0,t-tc),0,sac(t-tp,10,.3));b=ideia(b,t,tc);r=DU[13]-t;return esc(b,max(0,r/.45)) if r<.45 else b
CE={i:globals()[f'c{i}'] for i in range(1,14)}
def quadro(k,t):
    fr=np.ascontiguousarray(CE[k](t)).copy()
    if k in(5,9) and t<.2:fr=esc(fr,t/.2)
    if k in(8,) and DU[k]-t<.25:fr=esc(fr,max(0,(DU[k]-t)/.25))
    tela.legenda(fr,CAP[k],t,CORES);return fr
if __name__=='__main__':
    if sys.argv[1]=='foto':
        L=[a.split(':') for a in sys.argv[3:]];r=[cv2.resize(quadro(int(k),float(t) if float(t)>=0 else DU[int(k)]+float(t)),(432,768),interpolation=cv2.INTER_AREA) for k,t in L];n=5
        while len(r)%n:r.append(np.zeros_like(r[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[i:i+n]) for i in range(0,len(r),n)])[...,::-1])
    elif sys.argv[1]=='dur':print(DU,sum(DU.values()));[print(k,[(p,round(x,2)) for p,x in zip(FA_[k].split(),WT[k])]) for k in FA_]
    else:
        for k in map(int,sys.argv[1:]):
            o=f'{EP}c{k:02d}.mp4';p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
            for i in range(round(DU[k]*30)):p.stdin.write(quadro(k,i/30).tobytes())
            p.stdin.close();assert p.wait()==0;os.replace(o+'.tmp.mp4',o);print(k,DU[k],flush=True)
