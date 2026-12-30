"""Aldranor, episodio 5: O muro ouviu. Animado cena por cena pelo Claude."""
import sys;_arg=sys.argv[:];sys.argv=['x']
from ferr import *
import arte as AR
sys.argv=_arg;EP='/home/claude/ep5m/';usa(EP,'/home/claude/aldranor/entrada/ep05/')
R_=json.load(open('/home/claude/aldranor/episodios/ep05/roteiro.json'))['cenas'];FA_={i:c['fala'] for i,c in enumerate(R_,1)}
TP=json.load(open(EP+'voz/tempos.json'))
PRE={1:.45,2:.35,3:.35,4:.45,5:.4,6:.3,7:.35,8:.35,9:.35,10:.4,11:.4,12:.35,13:.4};POS={1:.9,2:.9,3:1.1,4:1.4,5:1.3,6:.9,7:1.0,8:1.2,9:1.2,10:1.0,11:1.0,12:1.5,13:1.7}
WT={k:[PRE[k]+x for x in VZ.casa(FA_[k],TP[str(k)]['w'])] for k in FA_};DU={k:round((PRE[k]+TP[str(k)]['d']+POS[k])*30)/30 for k in FA_}
def w(k,p,n=0):
    l=[i for i,x in enumerate(FA_[k].split()) if VZ.limpo(x)==VZ.limpo(p)];return WT[k][l[n]]
CAP={}
for k,f in FA_.items():
    q=VZ.quebra(f);CAP[k]=[(WT[k][a],WT[k][q[j+1][0]] if j+1<len(q) else PRE[k]+TP[str(k)]['d']+.3,tx) for j,(a,tx) in enumerate(q)]
O2,A2,Y2,X2=(255,176,72),(128,186,255),(255,220,120),(214,150,255)
CORES={**{x:O2 for x in('Íria','Bento','Ana','Aldrava')},**{x:A2 for x in('Noro','Runa','Jonas','Norvão')},**{x:X2 for x in('muro','cresceu','crescido','crescer','ouviu','tremiam','guerra')},**{x:Y2 for x in('Aldranor','ninguém','gancho','janela','barriga','pai','voz','grito','reino','espião','isca','coroa','velas','tempo','corda','palmo','fresta','estreita','baixinho','descer','ideia','melhores')}}
POL={
'muro1':(1,[[(0,486),(60,440),(130,375),(200,308),(270,237),(305,202),(335,180),(400,178),(540,178),(690,178),(742,180),(760,198),(800,220),(900,335),(1000,440),(1080,506),(1080,1160),(0,1160)]]),
'jonas2':(2,[[(350,330),(400,325),(430,350),(430,400),(500,440),(540,430),(560,480),(625,508),(612,470),(640,420),(625,385),(640,345),(690,312),(760,318),(820,370),(850,420),(870,450),(850,510),(800,540),(850,590),(868,640),(845,700),(840,740),(820,780),(790,830),(700,850),(660,895),(600,870),(570,920),(480,965),(440,1030),(412,1080),(395,1130),(330,1112),(322,1200),(300,1260),(270,1282),(180,1215),(170,1150),(200,1130),(280,1160),(290,1080),(310,1030),(340,960),(360,920),(400,890),(395,800),(360,840),(310,830),(290,900),(270,960),(240,975),(165,900),(160,815),(190,800),(230,860),(250,790),(265,710),(300,650),(350,625),(400,650),(385,590),(385,540),(400,525),(395,410),(355,400)]]),
'braco3':(3,[[(492,470),(520,458),(548,462),(562,515),(585,525),(575,570),(605,605),(690,590),(700,640),(680,690),(640,715),(590,735),(540,710),(530,660),(505,590),(492,530)]]),
'ana4':(4,[[(255,520),(275,420),(350,290),(440,245),(520,240),(600,255),(680,330),(740,430),(762,520),(740,590),(660,660),(620,680),(780,760),(830,780),(868,830),(865,920),(878,960),(870,1020),(895,1240),(170,1240),(210,1140),(185,1040),(200,900),(230,800),(290,710),(420,685),(330,665),(270,610)]]),
'aba4':(4,[[(698,870),(692,800),(640,690),(700,710),(780,775),(790,870),(815,890),(828,940),(858,915),(878,960),(870,1030),(895,1242),(778,1242),(770,1120),(745,1000)]]),
'mao4':(4,[[(780,795),(820,778),(868,822),(866,880),(838,942),(822,895),(790,872)]]),
'iria6':(6,[[(0,805),(80,790),(110,765),(45,775),(45,745),(95,725),(130,680),(180,662),(242,690),(240,770),(255,745),(258,690),(225,655),(222,600),(270,575),(312,640),(308,685),(290,705),(285,770),(270,805),(210,808),(215,880),(248,950),(280,975),(270,1000),(40,1000),(35,960),(0,930)]]),
'noro6':(6,[[(785,800),(810,790),(850,800),(862,770),(820,755),(788,690),(850,652),(905,665),(930,710),(965,745),(1000,768),(1060,795),(1079,800),(1079,935),(1000,935),(1030,960),(1050,985),(1030,1002),(1000,990),(970,930),(900,950),(870,930),(852,1000),(785,978),(830,950),(832,900),(775,897),(775,830)]]),
'gancho6':(6,[[(953,1285),(992,1285),(992,1330),(985,1372),(1017,1362),(1014,1400),(985,1397),(973,1420),(955,1397),(928,1395),(928,1355),(955,1375),(962,1330)]]),
'biria7':(7,[[(210,905),(290,878),(340,910),(430,960),(560,1060),(620,1098),(642,1135),(700,1170),(755,1240),(826,1345),(810,1366),(745,1290),(720,1325),(660,1300),(645,1250),(580,1205),(560,1235),(515,1220),(510,1170),(400,1120),(250,1030),(200,980)]]),
'bnoro7':(7,[[(190,1378),(240,1290),(300,1230),(308,1190),(370,1165),(430,1200),(430,1262),(385,1275),(367,1332),(310,1352),(280,1312),(212,1390)]]),
'pedra11':(11,[[(475,680),(490,632),(530,608),(590,598),(638,650),(645,700),(620,742),(560,758),(520,752),(505,742),(478,720)]]),
'mao11':(11,[[(0,650),(60,730),(130,800),(190,870),(270,912),(330,932),(345,960),(420,890),(470,810),(468,750),(490,742),(520,750),(528,790),(500,890),(540,915),(620,905),(800,855),(826,880),(800,915),(640,960),(640,985),(870,980),(882,1015),(850,1040),(640,1055),(640,1070),(840,1105),(848,1140),(810,1158),(620,1130),(595,1160),(656,1295),(630,1320),(605,1310),(540,1200),(400,1180),(340,1160),(290,1240),(240,1242),(170,1215),(0,1195)]]),
'bento12':(12,[[(0,605),(70,625),(58,560),(95,490),(150,430),(235,345),(290,345),(340,298),(400,320),(460,350),(497,385),(520,520),(520,620),(538,690),(525,715),(500,780),(527,850),(505,920),(500,1030),(480,1080),(480,1130),(430,1210),(495,1200),(495,1540),(0,1540)]]),
'runa12':(12,[[(584,500),(650,455),(740,433),(850,480),(960,590),(1079,700),(1079,1540),(590,1540),(590,1060),(584,830)]]),
'muro13':(13,[[(466,92),(606,92),(610,1200),(462,1200)]]),
}
def CT(n):return corta(n,*POL[n])
def FU(nm,n,qs,poly=()):
    def m():
        l=[CT(q)[1] for q in qs]
        for p in poly:z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[np.int32(p)],255);l.append(z)
        return l
    return limpo_(nm,n,m() if ('lp',nm) not in S else [])
def tri(v,n):v=np.asarray(v)%(2*n);return np.where(v<n,v,2*n-1-v)
def grao(mask,f,g):
    k=cv2.GaussianBlur(mask.astype(np.float32),(0,0),4)[...,None];return (g*(1-k)+f*k).astype(np.uint8)
YY,XX=np.arange(H)[:,None].repeat(W,1),np.arange(W)[None,:].repeat(H,0)
def larga(n,k=21):return cv2.dilate(CT(n)[1],np.ones((k,k),np.uint8))>0
def bate(t,ts,d=.42):return sum(max(0,1-(t-q)/d)**1.6 for q in ts if t>=q)
def trem(t,ts,v=5):return sum(math.exp(-(t-k)*v) for k in ts if t>=k)
def fecha(b,box,a):
    "fecha (a>0) ou abre (a<0) uma boca desenhada"
    return b if abs(a)<.5 else deform(b,box,lambda ux,uy:(0*ux,(uy-.5)*a*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
def fala(t,k,p0,p1,s=0):
    "abre e fecha a boca enquanto a palavra dura; 0 fechada, 1 aberta"
    if not p0<=t<p1:return 0
    q=int(t*15)/15;return .35+.65*abs(math.sin(q*11+s))
def vento(b,box,t,a=8,s=0,f=2.2,lado=0):
    "cabelo e pano: mexe no meio da caixa e para nas bordas"
    return deform(b,box,lambda ux,uy:(a*np.sin(t*f+s+uy*4-ux*2)*np.sin(np.pi*ux)*np.sin(np.pi*uy),a*.5*np.sin(t*f*.8+s+ux*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
def lagrima(b,p0,p1,q,s=12):
    if not 0<q<1:return
    u=q**1.6;x=p0[0]+(p1[0]-p0[0])*u;y=p0[1]+(p1[1]-p0[1])*u;x,y=int(x//4*4),int(y//4*4)
    cv2.rectangle(b,(x-s//2-3,y-s//2-3),(x+s//2+3,y+s+3),(150,120,190),-1);cv2.rectangle(b,(x-s//2,y-s//2),(x+s//2,y+s),(214,226,255),-1);cv2.rectangle(b,(x-s//4,y-s//4),(x,y),(255,255,255),-1)
def som_chao(b,x,y,rx,ry,k=.55):
    x0,x1,y0,y1=max(0,int(x-rx)),min(W,int(x+rx)),max(0,int(y-ry)),min(H,int(y+ry))
    if x1<=x0 or y1<=y0:return
    Y,X=np.mgrid[y0:y1,x0:x1];m=(np.clip(1.2-np.hypot((X-x)/rx,(Y-y)/ry),0,.6)/.6*k)[...,None];b[y0:y1,x0:x1]=(b[y0:y1,x0:x1]*(1-m)).astype(np.uint8)
def puxa(b,c,g,yt,ya,p=1.,x0=0,x1=W):
    "estica o muro para cima (g>0) ou abaixa (g<0): so a parte entre yt e ya se move"
    ys=np.arange(0,ya+1,dtype=np.float64);yo=ys-g*np.clip((ya-ys)/(ya-yt),0,1.0)**p;m=np.interp(np.arange(ya),yo,ys);yy=m.astype(np.float32)[:,None].repeat(x1-x0,1);xx=np.arange(x0,x1,dtype=np.float32)[None,:].repeat(ya,0)
    l=cv2.remap(c,xx,yy,cv2.INTER_LINEAR);k=cv2.merge([l[...,3]]*3);r=b[:ya,x0:x1];r[:]=cv2.add(cv2.multiply(l[...,:3],k,scale=1/255),cv2.multiply(r,255-k,scale=1/255));return b
# ---- 1. O muro cresce
PD1=((302,370,30),(245,543,28),(770,320,26),(828,478,24),(320,430,20),(287,425,16),(312,466,16),(768,382,20),(879,512,22),(852,558,20),(840,345,16))
def f1():
    if 'f1' not in S:
        a=A3(1);m=np.zeros((H,W),np.uint8)
        for x,y,r in PD1:cv2.circle(m,(x,y),r,255,-1)
        g=preenche(a,m,5);k=CT('muro1')[1].copy();k[1000:]=255;S['p1']=[]
        for x,y,r in PD1[:4]:
            c=a[y-r:y+r,x-r:x+r];Y,X=np.mgrid[-r:r,-r:r];S['p1'].append(np.dstack([c,((np.hypot(X,Y)<r-3)*255).astype(np.uint8)]))
        ju=cv2.cvtColor(g,cv2.COLOR_RGB2GRAY);ju=((ju<26)&(k>0)).astype(np.uint8);ju[1230:]=0;ju=cv2.morphologyEx(ju,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));c=g.copy()
        S['f1']=(g,np.dstack([g,k]),cv2.GaussianBlur(ju.astype(np.float32),(0,0),5))
    return S['f1']
def muro1(t,K,G,ap=0.,luz=0.):
    "K: instantes dos trancos; G: quanto sobe em cada um"
    g,c,ju=f1();h=bate(t,K,.7);b=g.copy();dg=0
    for k,v in zip(K,G):dg+=v*(1-(1-lp(t,k,k+.32))**1.0)+v*.12*math.sin(min(1,max(0,(t-k-.30)/.25))*math.pi)
    if h>.02 or luz>0:
        c=c.copy();on=np.clip(1-np.abs((np.arange(H)[:,None]-(1250-1500*((t*1.6)%1)))/420.),0,1);q=(ju*(on*.6+.4)*(min(1.2,h)+luz))[...,None];c[...,:3]=np.clip(c[...,:3]+q*np.float32((150,60,235)),0,255).astype(np.uint8)
    b[1000:]=c[1000:,:,:3]
    b=puxa(b,c,dg,178,1000,1.15);return b,h
def cascalho(b,t,K,n=26,cor=(120,84,190)):
    R=random.Random(12)
    for j,k in enumerate(K):
        for i in range(n):
            l=R.choice([0,1]);x=R.uniform(180,420) if l else R.uniform(680,900);v=R.uniform(-60,60);u=t-k-R.uniform(0,.3);s=R.choice([10,14,20])
            if 0<u<1.5:
                y=R.uniform(200,330)+90*u+760*u*u;X=x+v*u+(-110 if l else 110)*u
                if y<1470:px(b,X//4*4,y//4*4,s,cor);px(b,X//4*4,y//4*4,s//2,(196,160,250))
            else:R.uniform(0,1)
def pedras1(b,t,K):
    f1()
    for j,k in enumerate(K):
        for i,a in enumerate(S['p1']):
            u=t-k-.06*i
            if 0<u<1.4:
                x0,y0=PD1[i][:2];M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),u*300*(1 if i%2 else -1),1);cola(b,cv2.warpAffine(a,M,a.shape[1::-1],flags=0),x0+(-90 if x0<540 else 90)*u-a.shape[1]/2,y0-120+70*u+820*u*u,1)
def casas1(b,t,tr=0):
    for i,(x,y,r,o) in enumerate(((85,1255,150,1),(78,1350,160,1),(218,1402,130,1),(303,1452,90,1),(982,1330,190,0),(827,1422,130,0),(741,1460,90,0))):glow(b,x,y,r,(255,130,40) if o else (50,130,255),.40*fl(t,i)*(1-.6*tr*abs(math.sin(t*23+i))))
def c1(t):
    tc,tn,tp,tm=w(1,'cresceu'),w(1,'ninguém'),w(1,'pedra'),w(1,'muro');K=(tm,tc,tc+.42,tn+.05);b,h=muro1(t,K,(14,50,42,14));tr=trem(t,K,4);casas1(b,t,min(1,tr))
    for k in K[1:]:po(b,t-k,330,34,(150,120,220));po(b,t-k,1480,20,(210,215,255))
    cascalho(b,t,K);pedras1(b,t,K[1:3]);R=random.Random(4)
    for k in K[1:3]: # a neve escorrega dos telhados
        q=t-k
        if 0<q<1:
            for i in range(50):x=R.choice([R.uniform(0,330),R.uniform(715,1075)]);y=1300-abs(x-540)*.25+R.uniform(0,60)+500*q*q+40;px(b,x//6*6,y//6*6,R.choice([8,12,16]),(214,222,255)) if y<1490 else None
    q=t-tp # a ultima pedrinha cai, quica e para
    if q>-.55:
        u=q+.55;y=980+0*u+1700*u*u if u<.55 else 1494-90*abs(math.sin(min(math.pi*2,(u-.55)*9)))*math.exp(-(u-.55)*4);x=540+40*min(1.2,u);px(b,x//4*4-12,min(y,1494)//4*4-14,30,(24,10,44));px(b,x//4*4-8,min(y,1494)//4*4-10,22,(150,120,214));px(b,x//4*4-8,min(y,1494)//4*4-10,10,(206,184,255));po(b,q,1500,10,(200,205,255))
    neve(b,t,80,190,-50);s=sum(sac(t-k,(8,30,24,10)[i],.5) for i,k in enumerate(K))
    e=ez((t-tn+.25)/1.0);z=1.75-.10*lp(t,0,tc)-.12*lp(t,tc,tc+.6);g=ez((t-tp+.5)/.8)
    return cam(b,540,330+ (980-330)*e+190*g,z+(1.02-z)*e+.42*g,s*.6,s)
# ---- 2. O gancho e a subida
def corda_(x):return float(np.interp(x,[0,100,200,300,340,500,600,750,880,1130,1250,1400,1590],[290,318,350,377,388,413,418,415,408,372,355,338,320]))
def tcorda():
    if 'tc' not in S:
        a=A3(2);r=[]
        for y in range(1150,1470):
            x=int(corda_(y));r.append(a[y,x-23:x+23])
        r=np.uint8(r);m=np.zeros(r.shape[:2],np.uint8)
        for i,l in enumerate(r):
            q=np.nonzero((l[:,0].astype(int)>l[:,2].astype(int)-6)&(l[:,0]>70))[0]
            if len(q):m[i,max(0,q.min()-6):q.max()+7]=255
            else:m[i,6:40]=255
        S['tc']=(r,m)
    return S['tc']
def corda(b,y0,y1,off=0,fn=corda_):
    r,m=tcorda();n=len(r)
    for y in range(max(0,int(y0)),min(H,int(y1))):
        x=int(fn(y))-23
        if x<0 or x+46>W:continue
        i=int(y+off)%(2*n);i=i if i<n else 2*n-1-i;k=m[i]>0;b[y,x:x+46][k]=r[i][k]
def f2():
    if 'f2' not in S:
        z=np.zeros((H,W),np.uint8);cv2.polylines(z,[np.int32([(corda_(y),y) for y in range(0,1600,20)])],False,255,54);cv2.circle(z,(912,104),92,255,-1)
        if ('lp','2') not in S:limpo_('2',2,[CT('jonas2')[1],z])
        f=S[('lp','2')].copy();a=A3(2);j=larga('jonas2',25)|(cv2.dilate(z,np.ones((9,9),np.uint8))>0);ed=np.interp(np.arange(H),[250,330,950,1600],[390,430,600,600])[:,None]
        ceu=j&(XX>ed)&(YY<960)&(XX<880);g=a[np.minimum(YY,880),880+tri(XX-880,190)];g[:240]=a[tri(np.arange(240),70)+240][:,880+tri(np.arange(W)-880,190)];o=grao(ceu,g,f)
        mu=j&(XX<=ed)&(XX>=285)&(YY>330);g=a[1290+tri(YY-1290,95),390+tri(XX-390,180)];o=grao(mu,g,o);S['f2']=o
        l=a[104-90:104+90,912-90:912+90];Y,X=np.mgrid[-90:90,-90:90];S['lua2']=np.dstack([l,((np.hypot(X,Y)<68)*255).astype(np.uint8)])
    return S['f2']
def lua2(b,x,y):
    glow(b,x,y,210,(60,110,255),.75);cola(b,S['lua2'],x-90,y-90)
def jonas2(t,ph,k=1.):
    "um braco puxa enquanto a perna empurra"
    c=CT('jonas2')[0];s=math.sin(ph)*k
    c=deform(c,(150,620,460,985),lambda ux,uy:(-10*s*np.sin(np.pi*ux)*np.sin(np.pi*uy),26*s*np.sin(np.pi*np.clip(ux,.02,.98))*np.clip(uy*3,0,1)*np.clip((1-uy)*8,0,1)))
    c=deform(c,(160,900,520,1300),lambda ux,uy:(8*s*np.sin(np.pi*ux)*np.sin(np.pi*uy),-22*s*np.sin(np.pi*np.clip(ux,.02,.98))*np.clip(uy*2,0,1)*np.clip((1-uy)*12,0,1)))
    c=deform(c,(600,540,880,870),lambda ux,uy:(4*np.sin(ph*.5+uy*3)*np.sin(np.pi*ux)*np.sin(np.pi*uy),9*s*np.sin(np.pi*ux)*np.sin(np.pi*uy)));return vento(c,(610,300,890,540),t,9,0,4)
def hook(b,x,y,rot,z=1.):
    c=CT('gancho6')[0][1270:1430,900:1046];M=cv2.getRotationMatrix2D((73,70),rot,z);cola(b,cv2.warpAffine(c,M,(146,160),flags=0),x-73,y-70)
def fio(b,p,e=9):
    p=np.int32(p);cv2.polylines(b,[p],False,(26,10,24),e+8);cv2.polylines(b,[p],False,(178,112,70),e);cv2.polylines(b,[p-[2,0]],False,(236,180,120),max(2,e//3))
def sobe2(t,y,ph,k=1.,vel=1.,lx=912,ly=104):
    b=f2().copy();lua2(b,lx,ly);corda(b,0,430+y);corda(b,1060+y,1590);x=corda_(400+y)-corda_(400);c=jonas2(t,ph,k);b=camada(b,c,x,y,1,420,500,1.6*math.sin(ph*.5)*k)
    for i,(X,Y,r) in enumerate(((845,1383,120),(925,1475,130),(840,1255,80),(912,1165,80))):glow(b,X,Y,r,(50,140,255),.35*fl(t,i))
    return b
def c2(t):
    tj,tg,ta,ts,tn=w(2,'jogou'),w(2,'gancho'),w(2,'alto'),w(2,'subiu'),w(2,'noite')
    if t<tj-.12: # Jonas olha para cima; a corda ainda nao tem gancho preso no alto
        b=sobe2(t,40,t*2.2,.25);b=b if pc(t,(.75,)) is None else b
        puf(b,600,500,t,1.5,.2,-1,-.3,50);neve(b,t,70,260,-120);b=cam(b,600,560-20*t,1.55+.05*t);a=1-lp(t,tj-.45,tj-.2)
        placa(b,[],t,-1) if a>.99 else None
        cen(b,tt('EPISÓDIO','px700',34,CL,3),540,210,a);cen(b,tt('5','ps',56,Y2,3),540,345-(20 if t<.12 else 0),a);return b
    if t<ts-.12: # o gancho voa e prende no topo
        b,_=muro1(0,(),());q=(t-tj+.12)/(tg-tj+.12);p=t-tg
        if q<1:
            u=q;x=860-250*u;y=1050-1350*u+490*u*u;rot=-900*u
        else:x,y,rot=610,190+10*abs(math.sin(p*20))*math.exp(-p*5),0
        ten=lp(t,tg,ta);pts=[]
        for i in range(26):
            v=i/25;X=x+(830-x)*v+(1-ten)*90*math.sin(v*math.pi*2+t*9)*v*(1-v)*3+ten*5*math.sin(t*60)*math.exp(-max(0,t-ta)*5)*math.sin(math.pi*v);pts.append((X,y+20+(1560-y)*v**1.05))
        fio(b,pts,9);hook(b,x,y+ (18 if q>=1 else 0),rot if q<1 else 180,.95)
        faisca(b,x,196,p,40,3);po(b,p,230,20,(190,190,250));neve(b,t,70,230,-90);s=sac(p,16,.3)
        return cam(b,640,470-170*ez(q),1.65+.12*lp(t,tg,ts),0,s)
    # a noite inteira: a lua atravessa o ceu
    q=t-ts+.12;T=DU[2]-ts+.12;ph=q*8.5;h=(ph/math.pi)%1;n=int(ph/math.pi);y=250-(n+ez(min(1,h*1.6)))*62;u=q/T
    b=sobe2(t,y,ph,1.,1.,620+520*u,300-250*math.sin(math.pi*(.15+.75*u)));b=esc(b,1-.12*math.sin(math.pi*u))
    R=random.Random(3)
    for i in range(12): # neve que a bota solta
        v=(q*1.6+i/12)%1;px(b,(210+R.uniform(-60,60))//6*6,(980+y+500*v*v+R.uniform(0,40))//6*6,R.choice([8,12]),(206,216,255))
    puf(b,600+corda_(400+y)-413,480+y,t,1.1,.2,-1,-.3,50);neve(b,t*1.7,90,300,-160);e=ez(q/1.2)
    return cam(b,480+40*e,700+y*.75-40*e,1.45-.27*e)
# ---- 3. A janela e o grito
JV=[(265,292),(575,378),(683,482),(795,485),(95,488),(418,612),(825,636),(690,765),(530,1045),(680,1045),(730,1215),(180,1370),(283,1590),(500,1590),(143,1870),(110,300)]
JV=[(int(x*.43),int(640+y*.43),7+int(y/330)) for x,y in JV]
def f3():
    if 'f3' not in S:f=FU('3',3,['braco3']).copy();a=A3(3);m=larga('braco3',25)&(((YY<600)&(XX<558))|((YY>=600)&(XX<np.interp(YY,[600,735],[600,700]))));S['f3']=grao(m,a[YY,np.maximum(XX-185,0)],f)
    return S['f3']
def vila3(b,t,k0,ks=None):
    "k0: luz da casa da Ana; ks: outras casas"
    if k0<1:
        r=b[900:1180,0:260];q=r.astype(np.float32);m=np.clip((q[...,0]-q[...,2]+60)/120,0,1)[...,None]*(1-k0);r[:]=np.clip(q*(1-m)+(q.mean(2,keepdims=True)*np.float32((.34,.24,.72)))*m,0,255).astype(np.uint8)
    glow(b,131,1007,150,(255,140,40),.65*k0*fl(t));glow(b,131,1040,260,(255,110,40),.25*k0)
    if ks:
        for i,((x,y,s),k) in enumerate(zip(JV,ks)):
            if k>0:
                cv2.rectangle(b,(x-s,y-s),(x+s,y+s),(120,40,20),-1);cv2.rectangle(b,(x-s+2,y-s+2),(x+s-2,y+s-2),(255,190,60),-1);cv2.line(b,(x,y-s),(x,y+s),(150,60,20),2);cv2.line(b,(x-s,y),(x+s,y),(150,60,20),2);glow(b,x,y,s*7,(255,140,40),(.7+.6*max(0,1-abs(k-.5)*2))*fl(t,i))
def onda3(b,t,t0,n=4):
    for i in range(n):
        q=(t-t0-.16*i)/1.1
        if 0<q<1:
            r=40+560*q;cx,cy=545,520
            for a in np.linspace(math.pi*.80,math.pi*1.06,int(10+16*q)):
                X=cx+r*math.cos(a-.0)-0;Y=cy-r*math.sin(a)*1.0+0;s=int(6+10*q);px(b,X//4*4,Y//4*4,s,tuple(int(v*(1-.45*q)) for v in (255,236,190)))
def c3(t):
    tt_,tj,ta,te,tg,tn=w(3,'topo'),w(3,'janela'),w(3,'acesa'),w(3,'E'),w(3,'gritou'),w(3,'Ana');b=f3().copy();luz=lp(t,tj-.05,tj+.12);vila3(b,t,luz)
    ar=1-lp(t,te-.05,tg);ab=lp(t,tg-.08,tg+.06);v=ab*(.6+.4*abs(math.sin(t*13)))*(1-lp(t,tn+.9,tn+1.1))
    b=vento(b,(500,290,820,560),t,10,0,3);b=fecha(b,(545,470,625,575),70*(1-v));b=respira(b,(690,480,1075,800),t,9,3.4 if t<te else 2.4)
    rec=ez((t-tg)/.15)*max(0,1-(t-tg)/1.6);c=CT('braco3')[0];b=camada(b,c,1.5*math.sin(t*2)*ar,0,1,665,655,1.5*ar-3*rec*math.sin(t*20))
    if ab<.5:puf(b,540,540,t,1.0,.1,-1,-.2,46)
    onda3(b,t,tg);onda3(b,t,tn,3)
    q=(t-tn+.02)/1.15
    if 0<q<1:g=tt('ANA!','ps',24,(255,220,150),2,4);z=1-.72*ez(q);g=cv2.resize(g,None,fx=z,fy=z,interpolation=0);cola(b,g,470-330*q**.9-g.shape[1]/2,440+500*q**1.3-g.shape[0]/2,min(1,(1-q)*5))
    neve(b,t,80,260,-130);s=sac(t-tg,8,.3)+sac(t-tn,8,.3)
    if t<tj-.18:return cam(b,680-10*t,600,1.75-.06*t)
    if t<te-.05:e=ez((t-tj+.18)/.35);g=lp(t,ta,te);return cam(b,680-470*e,600+420*e,1.70+.75*e+.25*g)
    e=ez((t-te+.05)/.4);return cam(b,210+330*e,1020-280*e,2.7-1.62*e+.05*lp(t,tn,DU[3]),s,s*.5)
# ---- 4. Ana
PELE=(255,168,112)
def f4():
    if 'f4' not in S:
        f=FU('4',4,['ana4']).copy();a=A3(4);m=larga('ana4',25);m[685:785,690:805]=True;m[1236:]=False;m[:212]=False;m[:,:148]=False;m[:,893:]=False
        g1=a[300+tri(YY-300,120),152+tri(XX-152,95)].astype(np.float32);g2=a[664+tri(YY-664,100),800+tri(XX-800,85)].astype(np.float32);k=np.clip((XX-330)/220.,0,1)[...,None]*1.;k=np.round(k*6)/6;g=(g1*(1-k)*np.clip(1.1-(YY-300)/900.,.3,1)[...,None]+g2*k).astype(np.uint8);S['f4']=grao(m,g,f)
    return S['f4']
def aba4():
    if 'ab4' not in S:
        m=CT('mao4')[1].copy();cv2.fillPoly(m,[np.int32(POL['mao4'][1][0]),np.int32([(780,790),(870,800),(872,900),(862,1000),(820,960),(790,880)])],255);m=cv2.dilate(m,np.ones((13,13),np.uint8));a=preenche(A3(4),m,5);k=cv2.max(CT('aba4')[1],cv2.morphologyEx(m,cv2.MORPH_ERODE,np.ones((9,9),np.uint8)));k[:,:]=np.where(XX>880,np.where(YY>1000,k,0),k);q=A3(4)[1050+tri(YY,130),790+tri(XX-790,32)];a[m>0]=q[m>0];S['ab4']=np.dstack([a,k])
    return S['ab4']
def c4(t):
    ta,tp,tn,tg,tab,tc,tm,tb=w(4,'Ana'),w(4,'apareceu'),w(4,'Não'),w(4,'gritou'),w(4,'abriu'),w(4,'casaco'),w(4,'mostrou'),w(4,'barriga');a=A3(4)
    e=ez((t-.15)/(tp+.25-.15));b=f4().copy();lu=.35+.65*lp(t,.1,tp+.2);b=esc(b,1) ;hb=bate(t,(tb+.05,tb+.85,tb+1.65),.5)
    c=CT('ana4')[0].copy()
    # piscar, boca, cabelo
    bl=pc(t,(tp+.35,tn+.45,tab-.35,tb-.35));palp(c,447,499,33,36,bl,PELE);palp(c,587,469,39,29,bl,PELE)
    sor=lp(t,tn+.3,tg+.4);c=deform(c,(480,540,590,610),lambda ux,uy:(0*ux,(9*(1-sor)*np.sin(np.pi*ux)-7*(1-sor)*(1-np.sin(np.pi*ux))*np.sin(np.pi*np.clip(ux,.02,.98)))*np.sin(np.pi*uy)))
    c=deform(c,(240,240,780,680),lambda ux,uy:(6*np.sin(t*2+uy*4)*np.clip(np.abs(ux-.5)*2.6-.55,0,1)*np.sin(np.pi*np.clip(ux,0,1))**.5*np.sin(np.pi*uy),0*ux));c=respira(c,(480,690,700,900),t,6,2.0)
    # a mao faz carinho na barriga; no fim o bebe chuta
    ca=lp(t,tm,tb);ph=t*2.4;c=deform(c,(300,1030,650,1225),lambda ux,uy:(-13*ca*math.sin(ph)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*1.2,-6*ca*math.cos(ph)*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
    for k in (tb+.55,tb+1.0):
        u=(t-k)/.3
        if 0<u<1:p=math.sin(math.pi*u);c=deform(c,(590,960,760,1130),lambda ux,uy:(-20*p*np.sin(np.pi*ux)*np.sin(np.pi*uy),0*ux))
    # o casaco fechado e a mao que abre
    fe=1-ez((t-tab+.05)/(tc+.15-tab));z=1+1.45*fe
    if fe>.002:
        o=aba4();M=np.float32([[z,0,895*(1-z)],[0,1,0]]);l=cv2.warpAffine(o,M,(W,H),flags=0);l[...,:3]=esc(l[...,:3].copy(),1-.12*fe);k=l[...,3:]>127;c=np.where(k,l,c)
        mm=CT('mao4')[0];l=cv2.warpAffine(mm,np.float32([[1,0,(825-895)*(z-1)+5*math.sin(t*3)*fe],[0,1,18*fe]]),(W,H),flags=0);c=np.where(l[...,3:]>127,l,c)
    c[...,:3]=esc(c[...,:3].copy(),.45+.55*lp(t,tp-.2,tp+.35));b=camada(b,c,210*(1-e),70*(1-e)-6*abs(math.sin(t*9))*(1-e),1,540,1240,-2*(1-e)+.5*math.sin(t*1.6))
    k=np.zeros((H,W),bool);k[1236:]=True;k[:,:147]=True;k[:,893:]=True;k[:212]=True;b[k]=a[k];b=esc(b,lu) if lu<1 else b
    flama(b,b.copy(),208,420,568,34,t,1,8);glow(b,208,520,360,(255,130,40),.45*fl(t));glow(b,208,520,90,(255,200,110),.4*fl(t))
    lagrima(b,(430,528),(424,612),(t-tn-.1)/.9,11);lagrima(b,(610,520),(612,640),(t-tab)/1.0,11);lagrima(b,(430,528),(424,612),(t-tb-.4)/1.0,11)
    if t>tb-.1:glow(b,580,1080,430,(255,170,90),.14*lp(t,tb-.1,tb+.3)+.34*hb)
    neve(b,t,60,230,-90)
    if t<tn-.15:return cam(b,540,700,1.02+.10*t)
    if t<tab-.2:q=t-tn+.15;return cam(b,520,520,1.95+.07*q)
    g=ez((t-tab+.2)/.5);h=ez((t-tm+.1)/.8);return cam(b,520+40*g+10*h,520+330*g+170*h,1.95-.62*g+.35*h+.04*max(0,t-tb))
# ---- 5. Ele ia ser pai
def jon5(t,fe=0.,susto=0.):
    b=A3(5).copy();b=vento(b,(10,60,1050,560),t,12,0,2.2);b=vento(b,(10,430,250,850),t,9,1,2.6);b=respira(b,(60,1050,1070,1540),t,13,2.4);b=fecha(b,(380,815,540,900),fe);return b
def coluna5():
    if 'co5' not in S:c=A3(13)[240:1100,466:607].copy();S['co5']=cv2.resize(np.vstack([c,c[::-1]]),None,fx=1.3,fy=1.3,interpolation=0)[:2100]
    return S['co5']
def c5(t):
    tv,ti,tp,te,tm,to=w(5,'voz'),w(5,'Ele'),w(5,'pai'),w(5,'E'),w(5,'muro'),w(5,'meio')
    tenta=(26+16*math.sin(int(t*12)/12*17))*(t<ti) ;ent=lp(t,tp-.05,tp+.2);b=jon5(t,tenta if t<ti else 30*(1-ent)-26*ent);bl=pc(t,(.35,tv+.12,tp-.18,te-.1))
    palp(b,313,627,54,66,bl,(240,122,88));palp(b,570,588,78,64,bl,(242,128,92))
    if ent>0:b=deform(b,(400,420,640,500),lambda ux,uy:(0*ux,14*ent*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
    lagrima(b,(284,712),(300,860),(t-tv)/1.0,16);lagrima(b,(622,640),(640,830),(t-ti-.1)/1.1,18);lagrima(b,(284,712),(300,860),(t-tp-.1)/.9,16);lagrima(b,(622,640),(640,830),(t-te-.1)/1.0,18)
    hb=bate(t,(tp+.02,tp+.75),.6);glow(b,60,800,620,(255,130,50),.16+.05*fl(t)+.35*hb+.12*ent)
    if t<tm-.1:
        if t<tv+.6:puf(b,440,880,t,.75,.0,-1,-.1,60,(196,200,255),.4)
        neve(b,t,80,230,-110);e=ez((t-ti+.1)/.5);g=lp(t,tp-.1,te);return cam(b,480,700-60*e,1.12+.03*t+.16*e+.10*g,1.5*math.sin(t*31)*(t<ti),0)
    q=t-tm+.1;A=A3(4).copy();palp(A,447,499,33,36,pc(t,(to+.5,)),PELE);palp(A,587,469,39,29,pc(t,(to+.5,)),PELE);lagrima(A,(610,520),(612,640),(t-to)/1.0,11);A=cam(A,530,760,1.42)
    o=np.zeros_like(b);ab=int(16*0);o[:,:540]=A[:,270:810];o[:,540:]=b[:,105:645];c=coluna5();ch=(q/.16)**2 if q<.16 else 1;y=-2100+2100*ch;j=sac(q-.16,14,.35)
    if y>-2099:x=540-c.shape[1]//2;yy=int(-y);h=min(H,2100-yy);r=c[yy:yy+h];o[:h,x-10:x+c.shape[1]+10]=(10,4,22);o[:h,x:x+c.shape[1]]=r
    if q>.16:
        R=random.Random(6)
        for i in range(46):
            u=q-.16
            if u<.9:X=540+R.choice([-1,1])*(90+R.uniform(20,330)*u**.6);Y=R.uniform(100,1400)+500*u*u;px(o,X//6*6,Y//6*6,R.choice([8,14,20]),R.choice([(120,84,190),(196,170,250)]))
        k=max(0,1-(q-.16)/.12)
        if k>0:o=cv2.add(o,np.full_like(o,int(90*k)))
    k=lp(t,to,to+.8);o[:,:450]=cv2.transform(o[:,:450].copy(),np.float32([[1+.06*k,0,0],[0,1-.05*k,0],[0,0,1-.15*k]]));o[:,630:]=cv2.transform(o[:,630:].copy(),np.float32([[1-.32*k,0,0],[0,1-.14*k,0],[0,0,1+.12*k]]))
    neve(o,t,60,220,-90);return cam(o,540,760,1.03+.035*max(0,q-.2),j*.5,j)
# ---- 6. O reino acorda; os irmaos sobem
def f6():
    if 'f6' not in S:S['f6']=FU('6',6,['iria6','noro6'],[[(90,540),(250,540),(320,580),(320,700),(225,690),(90,690)],[(745,800),(860,800),(860,930),(745,930)]]);a=A3(6);f=S['f6'].copy();m=larga('iria6',31);m[540:1003,90:330]=True;m[1004:]=False;f=grao(m,a[YY,np.minimum(XX+325,W-1)],f);m=larga('noro6',31);m[780:940,735:870]=True;m[1004:]=False;m[:,:720]=False;S['f6']=grao(m,a[YY,np.maximum(XX-340,0)],f)
    return S['f6']
def anda6(b,n,t,dx,ph,k,az):
    c=CT(n)[0];s=math.sin(ph)*k
    if n=='iria6':
        c=deform(c,(0,640,190,960),lambda ux,uy:(12*np.sin(t*5-ux*5)*(1-ux)*np.clip(ux*9,0,1),12*np.sin(t*5.4-ux*6+uy)*(1-ux)*np.clip(ux*9,0,1)*np.sin(np.pi*np.clip(uy,.03,.97))))
        c=deform(c,(20,870,300,1004),lambda ux,uy:(16*s*(ux-.5)*2*uy*np.sin(np.pi*np.clip(ux,.03,.97)),9*abs(s)*np.sin(np.pi*ux)*uy*np.clip((1-uy)*9,0,1)));px_,py_=170,1000;flama(c[...,:3],c[...,:3].copy(),268,580,690,46,t,1,9)
    else:
        c=deform(c,(930,690,1079,950),lambda ux,uy:(12*np.sin(t*5+ux*5)*ux*np.clip((1-ux)*9,0,1),12*np.sin(t*5.4+ux*6+uy)*ux*np.clip((1-ux)*9,0,1)*np.sin(np.pi*np.clip(uy,.03,.97))))
        c=deform(c,(770,880,1060,1006),lambda ux,uy:(16*s*(ux-.5)*2*uy*np.sin(np.pi*np.clip(ux,.03,.97)),9*abs(s)*np.sin(np.pi*ux)*uy*np.clip((1-uy)*9,0,1)));c=deform(c,(765,785,845,905),lambda ux,uy:(9*math.sin(t*4.4)*uy*np.sin(np.pi*ux),0*ux));px_,py_=900,1000
    som_chao(b,px_+dx,1004,120,12,.45);b=camada(b,c,dx,-8*abs(math.sin(ph))*k,1,px_,py_,1.4*s);return b
def c6(t):
    tg,ta,tr,tj,td,ti,tn,ts,tu,tl=w(6,'grito'),w(6,'acordou'),w(6,'reino'),w(6,'Jonas'),w(6,'descer'),w(6,'Íria'),w(6,'Noro'),w(6,'subiram'),w(6,'um'),w(6,'lado')
    if t<tj-.12: # as janelas acendem uma a uma
        b=A3(3).copy();od=[7,5,8,2,9,10,1,3,4,11,12,13,6,0,14,15];ks=[0]*len(JV)
        for i,j in enumerate(od):ks[j]=lp(t,ta-.05+.085*i,ta+.09+.085*i) if t>=ta-.05+.085*i else 0
        vila3(b,t,1,ks)
        for i in range(4):
            q=(t-.0-.22*i)/1.0
            if 0<q<1:
                for a in np.linspace(-.9,.5,22):r=60+520*q;px(b,(420-r*math.cos(a))//4*4,(860-r*math.sin(a)*-1)//4*4,8,(255,236,190))
        b=esc(b,1+.25*min(1,sum(ks)/10));neve(b,t,50,200,-90);return cam(b,185,1060-10*t,2.35-.10*t)
    if t<ti-.16: # Jonas escorrega pela corda
        q=t-tj+.12;y=-330+520*max(0,q-.12)**2.0;ph=q*22;b=sobe2(t,y,ph,.45);R=random.Random(8)
        for i in range(22):u=(q*2.4+i/22)%1;px(b,(corda_(400+y)+R.uniform(-60,60))//6*6,(340+y-260*u)//6*6,R.choice([6,10,14]),(226,220,255)) if q>.15 else None
        neve(b,t,80,-120 if q>.2 else 200,-60);return cam(b,520,620+min(420,max(-60,y*.75)),1.28,3*math.sin(t*50)*min(1,q))
    b=f6().copy();t0=ti-.16;ch=tl+.15;vai=lambda a:ez((t-a)/(ch-a))
    di=float(np.interp(t,[t0,ti+.28,ts,ch],[-250,-35,-28,0]));dn=float(np.interp(t,[tn-.25,tn+.2,ts,ch],[250,35,28,0]));k=1-lp(t,ch-.05,ch+.1);b=deform(b,(900,990,1040,1430),lambda ux,uy:(13*math.sin(t*2.6)*uy*np.sin(np.pi*ux),0*ux))
    b=anda6(b,'iria6',t,di,t*9,k,0);b=anda6(b,'noro6',t,dn,t*9+1.2,k,1)
    glow(b,268+di,640,300,(255,130,40),.55*fl(t));glow(b,805+dn,865,260,(50,140,255),.6*fl(t,3));glow(b,268+di,1010,260,(255,110,40),.22);glow(b,805+dn,1010,240,(50,130,255),.25)
    if t>ch:s_=.5+.5*math.sin(t*6);puf(b,240,760,t,1.0,.1,1,-.2,30);puf(b,815,755,t,1.0,.5,-1,-.2,30)
    neve(b,t,80,240,-120)
    if t<tn-.14:return cam(b,190+.55*di+60,820,2.0-.05*(t-ti))
    if t<ts-.05:return cam(b,880+.55*dn-40,820,2.0-.05*(t-tn))
    e=ez((t-ts+.05)/.5);g=lp(t,ch-.1,DU[6]);return cam(b,540,830-20*e,1.5-.42*e+.12*g,0,sac(t-ch,6,.25))
# ---- 7. Espiao e isca
def f7():
    if 'f7' not in S:S['f7']=FU('7',7,['biria7','bnoro7'])
    return S['f7']
def balao(b,x,y,im,t,t0,t1,cor,lado):
    if not t0<t<t1:return
    q=t-t0;z=(1.14 if q<.07 else 1)*(1-lp(t,t1-.1,t1));l=int(160*z);y=int(y+5*math.sin(t*4))
    if l<20:return
    for d,c in ((13,(16,8,28)),(7,cor)):
        cv2.rectangle(b,(x-l-d+14,y-l-d),(x+l+d-14,y+l+d),c,-1);cv2.rectangle(b,(x-l-d,y-l-d+14),(x+l+d,y+l+d-14),c,-1)
        for i in range(3):cv2.rectangle(b,(x+lado*(50+i*16)-20+i*4-d//2,y+l+i*15-2),(x+lado*(50+i*16)+20-i*4+d//2,y+l+i*15+15+d//2),c,-1)
    m=2*l-14;b[y-m//2:y-m//2+m,x-m//2:x-m//2+m]=cv2.resize(im,(m,m),interpolation=0)
def espiao(t,t0):
    "como Iria imagina Jonas: no escuro, espiando por uma fresta de luz"
    im=cv2.resize(A3(2)[300:560,590:850],(246,246),interpolation=cv2.INTER_AREA);g=(im.mean(2,keepdims=True)*np.float32((.50,.62,.50))).astype(np.uint8);k=min(1,max(0,(t-t0-.05)/.25));y0,y1=int(100-22*k),int(104+30*k);o=esc(g,.42);o[y0:y1]=esc(im[y0:y1].copy(),1.15);cv2.rectangle(o,(0,y0-4),(246,y0),(12,20,12),-1);cv2.rectangle(o,(0,y1),(246,y1+4),(12,20,12),-1);d=int(5*math.sin(t*6));return np.roll(o,d,1)
def isca(t):
    "como Noro imagina Ana: presa num anzol"
    im=cv2.resize(A3(4)[330:670,340:680],(246,246),interpolation=cv2.INTER_AREA);o=np.full((246,246,3),(20,26,84),np.uint8);dy=int(6*math.sin(t*5));p=cv2.resize(im,(150,150),interpolation=0);x=48+int(10*math.sin(t*3));Y,X=np.mgrid[-75:75,-75:75];m=np.hypot(X,Y)<73;o[88+dy:238+dy,x:x+150][m]=p[m];cv2.circle(o,(x+75,163+dy),74,(255,150,50),4)
    cv2.line(o,(x+75,0),(x+75,60+dy),(26,10,24),9);cv2.line(o,(x+75,0),(x+75,60+dy),(220,226,250),4);cv2.ellipse(o,(x+61,66+dy),(17,24),0,-60,190,(26,10,24),13);cv2.ellipse(o,(x+61,66+dy),(17,24),0,-60,190,(220,226,250),7);return o
def c7(t):
    ti,tj,te,tn,ta,tis=w(7,'Íria'),w(7,'Jonas'),w(7,'espião'),w(7,'Noro'),w(7,'Ana'),w(7,'isca');fim=PRE[7]+TP['7']['d'];b=f7().copy()
    vi=fala(t,7,ti,tn-.35);vn=fala(t,7,tn,fim+.05,1);amb=lp(t,fim+.12,fim+.25)
    if amb>0:vi=vn=0;vi=.4+.6*abs(math.sin(t*13));vn=.4+.6*abs(math.sin(t*12+1))
    b=vento(b,(0,370,500,860),t,8,0,2.4);b=vento(b,(530,300,1060,620),t,9,1,2.6);b=respira(b,(560,760,1070,1300),t,9,2.8,1);b=respira(b,(0,760,330,1300),t,8,2.8)
    b=fecha(b,(325,665,430,765),62*(1-vi));b=fecha(b,(670,655,785,752),58*(1-vn));bl=pc(t,(tj-.2,tn+.3));palp(b,372,617,30,30,bl,(250,170,120));palp(b,708,605,28,26,pc(t,(.6,ta-.2)),(236,150,110))
    # os bracos: recuam e apontam na palavra
    def ponta(q0):return lp(t,q0-.22,q0-.06)*(1-lp(t,q0-.05,q0+.04))
    r1=ponta(te);r2=ponta(tis);g1=max(0,1-(t-te)/.5)*(t>te);g2=max(0,1-(t-tis)/.5)*(t>tis);a1=.5*math.sin(t*3)
    b=camada(b,CT('bnoro7')[0],26*r2-6*g2*math.sin(t*50),-34*r2+3*math.sin(t*3.3)+5*g2,1,420,1210,-5*r2);b=camada(b,CT('biria7')[0],-20*r1+6*g1*math.sin(t*50),-8*r1+4*g1,1,240,940,7*r1+a1);a=A3(7);b[1392:]=a[1392:]
    if g1>0:faisca(b,815,1390,t-te,16,2,(150,190,255),260)
    if g2>0:faisca(b,195,1390,t-tis,16,3,(255,190,120),260)
    if vi>.3:puf(b,430,740,t,.9,0,1,-.15,40)
    if vn>.3:puf(b,660,735,t,.9,.4,-1,-.15,40)
    li=lp(t,ti-.1,ti+.1)*(1-lp(t,tn-.2,tn));ln=lp(t,tn-.1,tn+.1)*(1-amb);o=b;m=np.clip((np.arange(W)-440)/200.,0,1)[None,:,None];o=(b*(1-.45*li*m-.45*ln*(1-m))).astype(np.uint8);glow(o,60,700,520,(255,110,40),.20*li+.10);glow(o,1020,700,520,(50,120,255),.22*ln+.10);neve(o,t,60,240,-120)
    s=sac(t-te,10,.25)+sac(t-tis,10,.25)
    if t<tn-.14:o=cam(o,330,800,1.42+.03*t,0,s);balao(o,830,430,espiao(t,tj),t,tj-.06,tn-.14,(255,150,50),-1);return o
    if t<fim+.12:o=cam(o,750,800,1.42+.03*(t-tn),0,s);balao(o,205,430,isca(t),t,ta-.06,fim+.12,(90,150,255),1);return o
    return cam(o,540,860,1.20-.06*lp(t,fim+.12,DU[7]),0,3*math.sin(t*40))
# ---- 8. Tudo o que estava guardado
def luta8(t,vi,vn,ava,k=0.):
    b=A3(8).copy();b=vento(b,(0,80,500,560),t,11,0,3);b=vento(b,(520,70,1079,560),t,11,1,3);b=fecha(b,(235,785,450,1015),150*(1-vi));b=fecha(b,(645,775,870,1015),150*(1-vn))
    b=deform(b,(0,0,592,1560),lambda ux,uy:(-ava*np.clip((1-ux)*592/85,0,1)*np.clip((uy*1560-150)/160,0,1),0*ux));b=deform(b,(500,0,1080,1560),lambda ux,uy:(ava*np.clip(ux*580/85,0,1)*np.clip((uy*1560-150)/160,0,1),0*ux))
    for j,(p0,p1) in enumerate((((215,880),(222,1010)),((880,870),(880,1010)),((262,680),(222,870)),((835,680),(878,850)))):lagrima(b,p0,p1,((t+j*.37)*1.1)%1.25,14)
    if vi>.45:puf(b,430,930,t,.55,0,1,-.1,80,(255,214,190),.5)
    if vn>.45:puf(b,640,930,t,.6,.3,-1,-.1,80,(190,210,255),.5)
    return b
def fundo8(cor,t,n=14):
    if 'an8' not in S:Y,X=np.mgrid[0:H:8,0:W:8].astype(np.float32);S['an8']=(np.arctan2(Y-760,X-540),np.hypot(X-540,Y-760))
    a,d=S['an8'];g=((np.sin(a*n+t*1.2)>.15)*.55+.25)*np.clip(1.15-d/1100,.12,1);return cv2.resize((g[...,None]*np.float32(cor)).clip(0,255).astype(np.uint8),(W,H),interpolation=0)
def c8(t):
    tg,tt_,tc,tp,tw=w(8,'gritaram'),w(8,'tudo'),w(8,'coroa'),w(8,'pai'),w(8,'guerra');cA,cP=tc-.22,tp-.2
    if cA<=t<cP-.05: # a coroa se parte
        q=t-cA;b=fundo8((120,60,170),t);r=t-tc-.12;im=np.asarray(AR.coroa(2,1. if r>0 else 0.));im=cv2.resize(im,None,fx=620/im.shape[1],fy=620/im.shape[1],interpolation=0);h,ww=im.shape[:2]
        glow(b,540,760,620,(255,170,60),.5);
        if r<=0:z=1.25-.25*ez(q/.14);i=cv2.resize(im,None,fx=z,fy=z,interpolation=0);cola(b,i,540-i.shape[1]/2,760-i.shape[0]/2)
        else:
            d=26+130*(1-math.exp(-r*4))
            for s_,c in ((-1,im[:,:ww//2]),(1,im[:,ww//2:])):
                p=np.zeros((h+160,c.shape[1]+160,4),np.uint8);p[80:80+h,80:80+c.shape[1]]=c;M=cv2.getRotationMatrix2D((p.shape[1]/2,p.shape[0]/2),-s_*26*(1-math.exp(-r*3)),1);p=cv2.warpAffine(p,M,p.shape[1::-1],flags=0);cola(b,p,540+(-ww//2 if s_<0 else 0)-80+s_*d,760-h/2-80+500*r*r)
            faisca(b,540,760,r,60,4,(255,220,120),900)
            if r<.08:b=cv2.add(b,np.full_like(b,70))
        return cam(b,540,760,1.05,0,sac(r,22,.35))
    if cP-.05<=t<tw-.3: # o pai: o trono vazio
        q=t-cP+.05
        if 'tr8' not in S:S['tr8']=cv2.imread('/home/claude/aldranor/entrada/ep04/01.png')[...,::-1].copy()
        b=esc(S['tr8'],.95);glow(b,540,560,420,(130,170,255),.30+.35*lp(t,tp,tp+.2));R=random.Random(4)
        for i in range(30):px(b,(380+R.uniform(0,320)+10*math.sin(t+i))//6*6,(300+(R.uniform(0,600)+t*40)%600)//6*6,6,(190,205,255))
        return cam(b,540,700-50*q,1.75+.35*q,0,sac(q,10,.25))
    vi=fala(t,8,.15,cA) if t<cA else .5+.5*abs(math.sin(t*14));vn=fala(t,8,tg-.3,cA,1) if t<cA else .5+.5*abs(math.sin(t*13+1));g=t-tw;ava=(10+8*math.sin(t*9)*0+14*abs(math.sin(t*6)))*min(1,vi+vn)*.8+ (10 if g>0 else 0);b=luta8(t,vi,vn,ava)
    if g>-.3:
        gg=max(0,g);k=lp(t,tw-.02,tw+.1);rl=max(0,1-(gg%.5)/.12) if 0<=g<1.05 else 0 # relampago e a luz roxa que sobe do muro
        gl=.35*k+.35*bate(t,(tw,tw+.55,tw+1.1),.5);glow(b,545,1500,900,(160,60,255),gl)
        for i in range(26):
            u=(t*.9+i/26)%1;px(b,(545+(i*53%170-85)*(1-.4*u)+18*math.sin(i+t*3))//6*6,(1480-900*u)//6*6,(8,12,16)[i%3],(214,140,255)) if k>.3 else None
        if g>=0:
            R=random.Random(9);p=[(545,-10)];y=0
            while y<1500*min(1,gg/.10):y+=R.uniform(40,90);p.append((545+R.uniform(-46,46),y))
            al=max(0,1-gg/.55)
            if al>0:z=b.copy();cv2.polylines(z,[np.int32(p)],False,(150,90,255),30);cv2.polylines(z,[np.int32(p)],False,(255,240,255),11);cv2.addWeighted(z,al,b,1-al,0,b)
        if rl>0:b=cv2.add(b,np.full_like(b,int(70*rl)))
    neve(b,t,60,260,-140);s=sac(g,34,.7)+4*math.sin(t*47)*min(1,vi)
    if t<cA:e=lp(t,0,cA);return cam(b,540,720,1.06+.14*e,0,s)
    return cam(b,540,760,1.22-.12*ez(g/.25)+.03*max(0,g),s*.6,s)
# ---- 9. As velas
PAV=[(135,1003,92),(255,968,120),(370,1028,92),(711,1035,92),(823,968,120),(946,1003,92)]
def f9():
    if 'f9' not in S:
        a=A3(9);p=a.astype(int);m=((p[...,0]>85)&(p[...,1]>.58*p[...,0])&(p[...,2]<.62*p[...,0])).astype(np.uint8);z=np.zeros_like(m);z[868:1040,112:492]=1;z[868:1040,594:968]=1
        for x,y,_ in PAV:z[y+8:,x-60:x+60]=0
        m=cv2.dilate(m*z,np.ones((23,23),np.uint8))*z
        for x0,x1 in((44,72),(1008,1040)):m[:,x0:x1]=0
        m=cv2.dilate(m,np.ones((25,25),np.uint8));m[:868]=0;m[:,498:584]=0
        for x,y,_ in PAV:m[y+8:,x-60:x+60]=0
        f=a.copy();g=a[806+tri(YY-806,56),XX];k=m>0;f=grao(k,g,f)
        for x,y,_ in PAV:cv2.rectangle(f,(x-5,y-8),(x+4,y+14),(70,30,24),-1)
        S['f9']=f
    return S['f9']
def chamav(b,x,y,h,l,t,sd,k=1.):
    "chama de vela em pixels: l=-1..1 e a inclinacao"
    q=int(t*15)/15;c=np.zeros((50,80,3),np.uint8);n=26;h=h*(1+.10*math.sin(q*17+sd*2)-.12*abs(l)*0)/5;M=[]
    for i in range(n):
        u=i/(n-1);X=40+l*h*1.45*u**1.25+(1.2*math.sin(q*14+sd+u*4))*u*(1-abs(l)*.5);Y=46-h*u*(1-.50*abs(l)*u)-abs(l)*2*math.sin(u*3.1)*math.sin(q*19+sd);r=3.3*(1-u)**.75*min(1,.55+u*3);M.append((X,Y,r))
    for g,cc,d in ((1.0,(255,150,30),1.0),(1.,(255,206,30),.1),(.55,(255,246,150),0)):
        for i,(X,Y,r) in enumerate(M):
            if g<1 and i>n*.62:break
            cv2.circle(c,(int(round(X)),int(round(Y))),max(0,int(round(r*g+d))),cc,-1)
    c=cv2.resize(c,(400,250),interpolation=0);o=np.dstack([c,(c.max(2)>0).astype(np.uint8)*255]);glow(b,x+l*h*3,y-h*3,230,(255,150,50),.55*k*fl(t,sd));cola(b,o,x-200,y-236)
def c9(t):
    tg,tv,tt_,ta,tn,tm,te=w(9,'grito'),w(9,'velas'),w(9,'tremiam'),w(9,'Aldrava'),w(9,'Norvão'),w(9,'mesmo'),w(9,'tempo');b=f9().copy();K=(tg,tt_,tt_+.40)
    j=sum(max(0,1-(t-k)/.42)**.8 for k in K if t>=k);fi=lp(t,tm-.05,tm+.08);T=DU[9];ap=0
    for i,(x,y,h) in enumerate(PAV):
        lado=1 if x<540 else -1;pr=(.10*math.sin(t*5+i*1.7)) if fi<1 else 0;tr=(.34*math.sin(t*38+i))*min(1,j)*(1-fi)
        l=lado*(min(1,j)*.62*(1-fi)+fi*(.95+.05*math.sin(t*22)))+pr*(1-fi)+tr*.5
        if ta-.1<t<tm-.05:l+=lado*.45*lp(t,(ta if lado>0 else tn)-.05,(ta if lado>0 else tn)+.1)
        chamav(b,x,y,h*(1-.10*min(1,j)),l,t,i if fi<.5 else 1)
    # a luz roxa corre nas pedras do muro, bem no meio
    g=fi*(.75+.25*math.sin(t*9))+.35*min(1,j)
    for y in range(420,1240,102):glow(b,540,y,95,(170,70,255),g*.75*(.6+.4*math.sin(t*6-y*.01)))
    for x0,k in((0,0),(560,1)):glow(b,255 if k==0 else 823,900,420,(255,120,40) if k==0 else (50,110,255),.14*fl(t,k))
    if fi>0:
        for i in range(30):
            u=(t*.8+i/30)%1;lx=1 if i%2 else -1;px(b,(540+lx*(400*(1-u)+40)+0)//6*6,(930-70*math.sin(u*3)+(i*37%90)-45)//6*6,(6,8,12)[i%3],(255,190,90) if u<.6 else (214,140,255))
    neve(b,t,46,200,-90);s=sum(sac(t-k,9,.3) for k in K)+sac(t-tm,16,.4)
    if t<tt_-.05:return cam(b,540,900,1.06+.05*t,0,s)
    if t<ta-.1:return cam(b,540,930,1.16+.10*(t-tt_),s*.5,s)
    if t<tn-.12:return cam(b,255,900,2.05+.08*(t-ta))
    if t<tm-.1:return cam(b,825,900,2.05+.08*(t-tn))
    e=ez((t-tm+.1)/.3);return cam(b,540,860,1.02+.20*lp(t,tm,T),0,s)
# ---- 10. A corda de medir
def f11():
    if 'f11' not in S:
        a=A3(11);z=np.zeros((H,W),np.uint8);z[0:620,536:586]=255;f=limpo_('11',11,[CT('pedra11')[1],CT('mao11')[1],z] if ('lp','11') not in S else []).copy()
        m=larga('mao11',49)|larga('pedra11',41);m[1262:]=False;xs=905+tri(XX-905,85);ys=np.clip(YY-0.057*(xs-XX),0,H-1).astype(int);g=a[ys,xs];m2=m.copy();o=grao(m2,g,f)
        mn=larga('mao11',111);mn[:1262]=False;o=grao(mn,a[YY,np.minimum(XX+200,W-1)],o);z=z>0;xs=600+tri(XX-600,55);o=grao(z,a[np.clip(YY-.10*(xs-XX)*1.,0,H-1).astype(int),xs],o);S['f11']=o
        t_=a[270:455,532:588];p=t_.astype(int);k=((p[...,0]>p[...,2]+10)&(p[...,0]>70)).astype(np.uint8);k=cv2.dilate(cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)),np.ones((9,9),np.uint8));k[:,22:34]=1;S['tc11']=np.dstack([t_,k*255])
    return S['f11']
def prumo(b,dy,ang):
    "a corda com a pedrinha; ang em graus, pendurada la do alto"
    f11();t_=S['tc11'];n=len(t_);l=np.zeros((H,W,4),np.uint8);fim=int(606+dy)
    for y in range(0,fim):l[y,532:588]=t_[(y-fim)%n]
    c=CT('pedra11')[0];M=np.float32([[1,0,0],[0,1,dy]]);p=cv2.warpAffine(c,M,(W,H),flags=0);k=p[...,3:]>127;l=np.where(k,p,l);R_=cv2.getRotationMatrix2D((560,-900),ang,1);l=cv2.warpAffine(l,R_,(W,H),flags=cv2.INTER_LINEAR);k=cv2.merge([l[...,3]]*3);return cv2.add(cv2.multiply(l[...,:3],k,scale=1/255),cv2.multiply(b,255-k,scale=1/255))
def bento10(t,puxa_=0.,susto=0.):
    b=A3(10).copy();b=vento(b,(0,0,480,480),t*.5,10,0,1.0);b=vento(b,(175,515,400,740),t,8,0,2.5)
    b=deform(b,(20,860,330,1395),lambda ux,uy:(15*np.sin(t*2.3+uy*4)*np.sin(np.pi*uy)*(1-ux)*np.clip(ux*7,0,1),7*np.sin(t*2+ux*5)*uy*np.clip((1-uy)*9,0,1)*np.sin(np.pi*ux)))
    b=respira(b,(300,760,520,1120),t,7,2.0);q=puxa_;b=deform(b,(500,740,690,960),lambda ux,uy:(0*ux,-20*q*np.sin(np.pi*ux)*np.sin(np.pi*uy)));A=3+9*abs(q)
    b=deform(b,(596,0,656,770),lambda ux,uy:(A*np.sin(t*7-uy*7)*np.sin(np.pi*uy)*np.sin(np.pi*ux),0*ux));return b
def c10(t):
    tb,tm,tmu,tc,td,to,ts,te,tch_=w(10,'Bento'),w(10,'medir'),w(10,'muro'),w(10,'corda'),w(10,'descia'),w(10,'topo'),w(10,'sempre'),w(10,'encostava'),w(10,'chão')
    if t<ts-.12:
        pu=sum(math.sin(math.pi*min(1,max(0,(t-k)/.35))) for k in (tm,tm+.4,td));b=bento10(t,pu);palp(b,374,611,15,17,pc(t,(.6,tmu)),(240,160,112));fa=lp(t,tmu,tmu+.3);b=fecha(b,(392,625,430,665),18*(1-.0)*(1-fa));puf(b,440,640,t,1.5,.2,.8,-.4,40)
        for i,(x,y,r) in enumerate(((79,870,110),(43,1015,120),(134,975,80),(136,805,60))):glow(b,x,y,r,(255,150,60),.30*fl(t,i))
        glow(b,60,640,520,(255,150,120),.10+.03*math.sin(t))
        if t>tc-.1: # um brilho desce pela corda, no a no
            y=-60+1000*lp(t,tc,to+.2)
            for k in (74,170,270,380,476,550,650,722):glow(b,626,k,70,(255,200,110),1.0*max(0,1-abs(k-y)/120))
        neve(b,t,34,120,-30)
        if t<tc-.1:e=ez(t/1.3);return cam(b,420+20*e,960-200*e,1.12+.42*e+.03*t)
        e=ez((t-tc+.1)/(to+.35-tc));return cam(b,610-90*e,250+470*e,1.9-.35*e)
    q=t-ts+.12;b=f11().copy();k=lp(t,ts-.1,te+.05);dy=250+306*k**2;ba=t-te-.05;dy-=34*abs(math.sin(min(math.pi,max(0,ba)*11)))*(ba>0)*math.exp(-ba*3);som_chao(b,565,1318,130*k,18,.5);b=prumo(b,dy,.5*math.sin(t*3)*(1-k))
    if ba>0: # neve cobre a base da pedra
        R=random.Random(5)
        for i in range(40):x=470+i*4.8;px(b,x//6*6,(1300+10*math.sin(i*.5)+R.uniform(-4,14))//6*6,R.choice([12,18,24]),R.choice([(190,170,255),(150,140,250),(236,206,250)]))
        for i in range(30):u=ba*1.7;px(b,(560+R.uniform(-150,150)*u)//6*6,(1300-R.uniform(60,240)*4*u*(1-u)*.6)//6*6,R.choice([8,12]),(226,220,255)) if u<1 else None
        glow(b,560,1240,230,(255,210,130),.5*max(0,1-ba/.8)+.10)
    b=cv2.transform(b,np.float32([[1.06,.06,0],[.04,.98,0],[0,0,.90]]));neve(b,t,24,120,-30);return cam(b,560,980+90*k,1.35+.12*k+.09*max(0,ba),0,sac(ba,8,.25))
# ---- 11. Um palmo
def c11(t):
    td,tn,tf,tp,tm,tc,tno=w(11,'dia'),w(11,'não'),w(11,'Faltava'),w(11,'palmo'),w(11,'muro'),w(11,'crescido'),w(11,'noite')
    if tm-.12<=t<tno-.1: # volta a noite: o muro subindo
        q=t-tm+.12;K=(tm+.05,tc,tc+.35);b,h=muro1(t,K,(40,70,60),0,.25);cascalho(b,t,K);pedras1(b,t,K[1:]);casas1(b,t,.5);neve(b,t*2,80,260,-60);s=sum(sac(t-k,20,.4) for k in K);b=cv2.transform(b,np.float32([[.92,.05,.03],[.05,.85,.05],[.05,.05,1.05]]));return cam(b,540,620-90*q,1.18+.10*q,s*.5,s)
    if t>=tno-.1: # Bento entende
        q=t-tno+.1;b=bento10(t,0);m_=b[625:668,388:432];pp=m_.astype(int);m_[(pp.min(2)>135)&(pp[...,0]-pp[...,2]<75)]=(58,16,30);b=deform(fecha(b,(385,618,436,672),-14),(388,622,452,690),lambda ux,uy:(0*ux,(-13*ux+4)*np.sin(np.pi*np.clip(ux,0,1))**.5*np.sin(np.pi*uy)));b=deform(b,(345,570,400,600),lambda ux,uy:(0*ux,8*np.sin(np.pi*ux)*np.sin(np.pi*uy)));puf(b,440,640,t,.9,.1,.8,-.4,40);b=esc(b,.95)
        # a sombra do muro passa por cima dele
        k=lp(t,tno,DU[11]);m=np.clip((XX-(1080-1250*k))/160.+.0,0,1)[...,None]*.42;b=(b*(1-m)+np.float32((20,6,60))*m*.5).astype(np.uint8);neve(b,t,34,130,-30);return cam(b,390,650-10*q,2.15+.16*q,1.2*math.sin(t*36),0)
    b=f11().copy();an=1.5*math.sin(t*3.2)*math.exp(-t*.35)*(1-lp(t,tf,tp));e=ez((t-tf-.05)/(tp-tf));dx=-900*(1-e);som_chao(b,565,1322,110,14,.35);mx=CT('mao11')[0]
    ab=lp(t,tp-.12,tp+.10) # os dedos abrem para medir
    mx=deform(mx,(560,840,900,1170),lambda ux,uy:(3*np.sin(t*3+uy*5)*ux*np.clip((1-ux)*9,0,1),(uy-.5)*-70*(1-ab)*ux*np.sin(np.pi*uy)*np.clip((1-ux)*9,0,1)))
    b=prumo(b,-18*(1-ab)*e,an);b=camada(b,mx,dx,14*(1-e)+2*math.sin(t*2.2),1,300,1050,-5*(1-e)+.4*math.sin(t*2))
    if tn-.05<t<tf+.4: # o vazio entre a pedra e a neve
        k=lp(t,tn-.05,tn+.1)*(1-lp(t,tf+.1,tf+.4))
        for y in range(790,1290,44):px(b,556,y+int(t*60)%44,12,tuple(int(60+v*k*.76) for v in (255,220,150))) if k>.3 else None
    if ab>0:
        k=ab*(.75+.25*math.sin(t*8));glow(b,497,745,90,(255,220,140),k*.8);glow(b,630,1312,90,(255,220,140),k*.8)
    neve(b,t,30,130,-30)
    if t<tn-.08:return cam(b,560,600+90*t,1.6-.04*t)
    q=ez((t-tn+.08)/.6);g=ez((t-tf)/.7);return cam(b,560-30*g,690+300*q-10*g,1.55-.10*q-.32*g+.05*lp(t,tp,tm),0,sac(t-tp,5,.2))
# ---- 12. O muro ouviu
def f12():
    if 'f12' not in S:
        f=FU('12',12,['bento12','runa12'],[[(522,680),(558,680),(558,800),(522,800)]]).copy();a=A3(12);m=(larga('bento12',19)|larga('runa12',19));m[:,494:587]=False;g=a[YY,np.where(XX<540,tri(XX,85),np.minimum(XX,W-1))];f=grao(m&(YY<520)&(XX<540),g,f);g=a[430+tri(YY-430,60),955-tri(XX-590,60)];mh=(XX>587)&(XX<790)&(YY>425)&(YY<580);f=grao(mh,a[378+tri(YY-378,46),XX],f);n=A3(10)[1388+tri(YY,95),700+tri(XX,370)];n=cv2.GaussianBlur(n,(0,0),40,sigmaY=14).astype(np.float32)*(1+.10*cv2.resize(np.random.default_rng(3).normal(0,1,(H//8,W//8)).astype(np.float32),(W,H),interpolation=0))[...,None];n=(n*np.clip(.75-(YY-520)/1500.,.3,1)[...,None]).clip(0,255).astype(np.uint8);f=grao((m|(YY>1100))&(YY>=505)&((XX<494)|(XX>=587)),n,f);v=np.clip((YY-1340)/190.,0,1)[...,None];S['f12']=(f*(1-v)+np.float32((9,2,44))*v).astype(np.uint8)
    return S['f12']
def fresta12(b,wd,t,k=1.):
    "rachadura com luz; wd e a meia largura"
    R=random.Random(4);pt=[(540+R.uniform(-7,7),y) for y in range(640,850,14)];n=len(pt)
    for i in range(n-1):
        u=1-abs(i/(n-1)-.5)*2;h=wd*u**.6
        if h<.6:cv2.line(b,(int(pt[i][0]),pt[i][1]),(int(pt[i+1][0]),pt[i+1][1]),(18,6,40),3);continue
        q=np.int32([(pt[i][0]-h-4,pt[i][1]),(pt[i][0]+h+4,pt[i][1]),(pt[i+1][0]+h+4,pt[i+1][1]),(pt[i+1][0]-h-4,pt[i+1][1])]);cv2.fillPoly(b,[q],(26,8,30));q=np.int32([(pt[i][0]-h,pt[i][1]),(pt[i][0]+h,pt[i][1]),(pt[i+1][0]+h,pt[i+1][1]),(pt[i+1][0]-h,pt[i+1][1])]);cv2.fillPoly(b,[q],tuple(int(v*k) for v in (255,190,90)));h*=.45;q=np.int32([(pt[i][0]-h,pt[i][1]),(pt[i][0]+h,pt[i][1]),(pt[i+1][0]+h,pt[i+1][1]),(pt[i+1][0]-h,pt[i+1][1])]);cv2.fillPoly(b,[q],tuple(int(v*k) for v in (255,240,180)))
    if wd>.6:glow(b,540,742,int(60+wd*9)//8*8,(255,150,60),.55*k*fl(t))
def c12(t):
    tb,tf,te,tfa,tx,tr,ta,to=w(12,'Bento'),w(12,'fresta'),w(12,'estreita'),w(12,'falou'),w(12,'baixinho'),w(12,'Runa'),w(12,'acho'),w(12,'ouviu');b=f12().copy()
    sh=lp(t,to-.02,to+.08);wd=13-8.6*sum(.34*lp(t,te+.17*i-.1,te+.17*i-.03) for i in range(3))-4.6*sh;fresta12(b,max(0,wd),t,1-.4*sh)
    # Bento chega correndo; Runa encosta do outro lado
    ch=tf-.1;q=min(1,max(0,t/ch));co=1-lp(t,ch-.05,ch+.12);x=-620*(1-q**.75);enc=lp(t,tfa-.2,tx);afa=lp(t,to+.05,to+.3);c=CT('bento12')[0];c=vento(c,(50,290,500,680),t,9,0,2.5+2*co)
    sus=fala(t,12,tfa,to+.35)*.8 if t>=ta-.05 else .25*lp(t,te,te+.3);c=fecha(c,(425,725,505,795),44*(1-sus));palp(c,464,631,25,30,pc(t,(te+.55,tr,)),(238,142,100));c=respira(c,(0,850,420,1500),t,9,3.2 if t<te else 2.2)
    mo=3*math.sin(t*2.1);c=deform(c,(380,770,530,1070),lambda ux,uy:(0*ux,mo*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
    b=camada(b,c,x-26*(1-enc)*(1-co)-22*afa+0,-20*abs(math.sin(t*12))*co+4*math.sin(t*1.7),1,250,1500,-3*co-1.2*(1-enc)+0*afa)
    r=CT('runa12')[0];r=vento(r,(584,440,1070,860),t,8,1,2.2);esb=lp(t,tr-.1,tr+.25);palp(r,604,706,21,26,pc(t,(te,tr+.5,ta+.25)),(244,150,112));palp(r,703,676,36,33,pc(t,(te,tr+.5,ta+.25)),(250,166,122))
    if sh>0:r=deform(r,(600,600,720,650),lambda ux,uy:(0*ux,9*sh*np.sin(np.pi*ux)*np.sin(np.pi*uy)));r=fecha(r,(630,770,705,812),-26*sh)
    r=respira(r,(640,850,1070,1500),t,8,2.1,1);b=camada(b,r,54*(1-esb)+20*afa+(1.4*math.sin(t*44) if afa>0 else 0),6*math.sin(t*1.5+1),1,840,1500,2*(1-esb))
    if t>=ta-.1 and t<to: # o cochicho atravessa a pedra
        for i in range(9):
            u=((t-ta)*1.5+i/9)%1;px(b,(505+100*u)//4*4,(742-26*math.sin(u*math.pi)+6*math.sin(i*2+t*6))//4*4,(6,8,10)[i%3],(255,226,170))
    if sh>0: # a luz roxa sobe pelas pedras: o muro ouviu
        p=t-to;b=esc(b,1-.34*sh)
        for i,y in enumerate((60,165,305,455,630,810,985,1165,1340,1470)):k=lp(p,(1480-y)/1700*.9,(1480-y)/1700*.9+.12);glow(b,540,y,120,(170,60,255),(.55+.25*math.sin(t*5-y*.004))*k)
        po(b,p,300,26,(150,120,220))
    neve(b,t,34,130,-30);s=sac(t-ch,6,.2)+sum(sac(t-te+.1-.17*i,5,.14) for i in range(3))+sac(t-to,18,.5)
    if t<tf+.25:return cam(b,420+60*q,820,1.22,0,s+3*math.sin(t*24)*co)
    if t<tfa-.12:e=ez((t-tf-.25)/.35);return cam(b,480+60*e,820-75*e,1.22+1.9*e+.25*lp(t,te,tfa),s*.5,s)
    e=ez((t-to+.02)/.5);return cam(b,540,740+130*e,1.62+.05*(t-tfa)-.55*e,s*.5,s)
# ---- 13. O que faz ele descer?
def f13():
    if 'f13' not in S:
        a=A3(13);f=a.copy();m=np.zeros((H,W),bool);m[40:330,440:634]=True;g=a[YY,np.where(XX<537,XX-190,XX+190).clip(0,W-1)];f=grao(m,g,f);l=A3(6)[147-150:147+150,519-150:519+150] if False else A3(6)[60:236,431:607];Y,X=np.mgrid[-88:88,-88:88];l=np.dstack([l,((np.hypot(X,Y)<71)*255).astype(np.uint8)])
        glow(f,537,150,190,(50,100,255),.8);cola(f,l,537-88,150-88);k=CT('muro13')[1].copy();q=np.zeros((H,W),np.uint8);q[92:1300,464:609]=255;q[100:,466:607]=255;k=q;p=a[60:110,470:602].astype(int);S['f13']=(f,np.dstack([a,k]))
    return S['f13']
def c13(t):
    tb,tc,tq,td,tco,tm=w(13,'briga'),w(13,'crescer'),w(13,'o',1),w(13,'descer'),w(13,'Comenta'),w(13,'melhores');f,c=f13();b=f.copy();K=(tb,tc,tc+.3)
    g=-58+20*lp(t,tb,tb+.25)+24*lp(t,tc,tc+.22)+22*lp(t,tc+.3,tc+.5);bai=ez((t-td-.02)/.7)-.35*ez((t-td-1.0)/.8);g=g-64*bai;b[1010:]=A3(13)[1010:];b=puxa(b,c,g,92,1010,1.1,455,620)
    for i,(x,y,r,o) in enumerate(((66,1300,110,1),(95,1350,70,1),(162,1348,80,1),(240,1376,70,1),(995,1330,100,0),(892,1355,80,0),(806,1378,60,0))):glow(b,x,y,r,(255,130,40) if o else (50,130,255),.40*fl(t,i))
    hb=bate(t,(td,td+.8,td+1.6,td+2.4,td+3.2,td+4.0),.6);k=lp(t,td-.1,td+.3)
    b=respira(b,(345,1240,462,1440),t,4,2.0);b=respira(b,(615,1240,735,1400),t,4,2.0,1.2);b=vento(b,(350,1195,435,1275),t,3,0,2);b=vento(b,(620,1170,710,1250),t,3,0,2);palp(b,421,1239,4,7,pc(t,(td+.6,tm)),(240,160,120)) if False else None
    vio=bate(t,K,.6)
    for y in range(140,1420,100):glow(b,537,y,95,(170,60,255),.55*vio)
    glow(b,482,1240,120,(255,160,80),.25*k+.65*hb);glow(b,592,1240,120,(80,150,255),.25*k+.65*hb)
    if t>td: # a luz das maos sobe por dentro do muro
        for i in range(30):
            u=((t-td)*.42+i/30)%1
            if (t-td)*.42>u-.02 or t-td>2.4:px(b,(537+44*math.sin(i*2.1+u*5))//4*4,(1235-1090*u)//4*4,(6,8,10)[i%3],(255,200,120) if i%2 else (150,200,255))
        glow(b,537,150,300,(120,170,255),.45*bai)
    for q in K:po(b,t-q,190,14,(150,120,220))
    neve(b,t,90,190,-60);s=sum(sac(t-q,13,.35) for q in K)
    if t<tq-.05:b=cam(b,537,480,1.55-.05*t,s*.5,s)
    else:
        e=ez((t-tq+.05)/.7);h=ez((t-tco+.5)/1.1);b=cam(b,537,480+720*e-440*h,1.50+.62*e-1.06*h-.012*max(0,t-tco) if t<tco+1 else 1.048,0,0) if False else cam(b,537,480+640*e-340*h,1.50+.55*e-1.0*h)
    b=ideia(b,t,tco);r=DU[13]-t;return esc(b,max(0,r/.45)) if r<.45 else b
CE={i:globals()[f'c{i}'] for i in range(1,14)}
def quadro(k,t):
    fr=np.ascontiguousarray(CE[k](t)).copy()
    if k in(4,10) and t<.2:fr=esc(fr,t/.2)
    if k in(3,9) and DU[k]-t<.2:fr=esc(fr,max(0,(DU[k]-t)/.2))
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
        while len(L)%6:L.append(np.zeros((570,430,3),np.uint8))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+6]) for i in range(0,len(L),6)])[...,::-1])
    elif sys.argv[1]=='fundos':
        L=[cv2.resize(x,(432,768),interpolation=cv2.INTER_AREA) for x in (f1()[0],f2(),f3(),f4(),f6(),f7(),f9(),f11(),f12(),f13()[0])];cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[:5]),np.hstack(L[5:])])[...,::-1])
    else:
        for k in map(int,sys.argv[1:]):
            o=f'{EP}c{k:02d}.mp4';p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
            for i in range(round(DU[k]*30)):p.stdin.write(quadro(k,i/30).tobytes())
            p.stdin.close();assert p.wait()==0;os.replace(o+'.tmp.mp4',o);print(k,DU[k],flush=True)
