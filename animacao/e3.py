"""Aldranor, episodio 3: A fresta. Animado cena por cena pelo Claude."""
import base3
from base3 import *
R_=json.load(open('/home/claude/aldranor/episodios/ep03/roteiro.json'))['cenas'];FA_={i:c['fala'] for i,c in enumerate(R_,1)}
TP=json.load(open(EP+'voz/tempos.json'))
PRE={1:.2,2:.3,3:.3,4:.3,5:.3,6:.3,7:.8,8:.35,9:.4,10:.45,11:.4,12:.3,13:.4};POS={1:.55,2:.8,3:.55,4:.7,5:.8,6:.9,7:1.0,8:.8,9:1.3,10:.9,11:1.1,12:1.0,13:1.6}
WT={k:[PRE[k]+x for x in VZ.casa(FA_[k],TP[str(k)]['w'])] for k in FA_};DU={k:round((PRE[k]+TP[str(k)]['d']+POS[k])*30)/30 for k in FA_}
def w(k,p,n=0):
    l=[i for i,x in enumerate(FA_[k].split()) if VZ.limpo(x)==VZ.limpo(p)];return WT[k][l[n]]
CAP={}
for k,f in FA_.items():
    q=VZ.quebra(f);CAP[k]=[(WT[k][a],WT[k][q[j+1][0]] if j+1<len(q) else PRE[k]+TP[str(k)]['d']+.3,tx) for j,(a,tx) in enumerate(q)]
O2,A2,Y2=(255,176,72),(128,186,255),(255,220,120)
CORES={**{x:O2 for x in('Aldrava','Íria','Bento','fogo','brasa','fogueira')},**{x:A2 for x in('Norvão','Noro','Runa','Jonas','inverno','congelar','ferro')},**{x:Y2 for x in('marretas','risco','machado','lenha','forja','lanterna','fresta','olho','traidores','mãos','soltaram','congelou','marca','nenhuma','ninguém','muro','veio','ideia','melhores')}}
# ---- ferramentas
def neve(b,t,n=70,v=190,vx=-50,sd=3,k0=.85,c=(225,232,255)):
    R=random.Random(sd)
    for i in range(n):
        p=R.uniform(.45,1.5);s=6 if p<.85 else 10 if p<1.25 else 14;x=(R.uniform(0,W)+t*vx*p+24*math.sin(t*R.uniform(.8,2)+i))%(W+20)-10;y=(R.uniform(0,H)+t*v*p)%(H+20)-10
        X,Y=int(x//2*2),int(y//2*2);q=b[max(0,Y):max(0,Y+s),max(0,X):max(0,X+s)]
        if q.size:k=k0*min(1,.35+.45*p);q[:]=np.uint8(q*(1-k)+np.array(c)*k)
def puf(b,x,y,t,per=2.2,ph=0,dx=-1,dy=-.25,r=70,c=(196,200,255),k0=.6):
    "bafo de frio, em blocos"
    u=(t/per+ph)%1/.62
    if u>=1:return
    R=random.Random(int(t/per+ph)+7);z=b.copy()
    for i in range(30):
        a=R.uniform(0,6.28);d=R.uniform(0,1)**.6*r*(.25+.75*u);X=int((x+dx*r*1.8*u+math.cos(a)*d)//8*8);Y=int((y+dy*r*1.8*u+.6*math.sin(a)*d)//8*8);s=int((8+14*u)*R.uniform(.7,1.4)//4*4)+6
        cv2.rectangle(z,(X-s//2,Y-s//2),(X+s//2,Y+s//2),c,-1)
    k=k0*min(1,u*6)*(1-u)**.8;cv2.addWeighted(z,k,b,1-k,0,b)
def _gelo():
    if 'gl' not in S:
        h,w_=H//8,W//8;Y,X=np.mgrid[0:h,0:w_].astype(np.float32);R=np.random.default_rng(4);d=np.minimum(np.minimum(X,w_-1-X)/w_,np.minimum(Y,h-Y)/h)*2
        for (a,q) in ((.34,9),(.2,22),(.12,60)):d+=a*(cv2.resize(R.random((int(q*1.8),q)).astype(np.float32),(w_,h),interpolation=cv2.INTER_CUBIC)-.5)
        for i in range(46): # agulhas de gelo saindo da borda
            x0=R.choice([0,w_-1]) if i%2 else R.uniform(0,w_);y0=R.uniform(0,h*.8) if i%2 else 0;a=math.atan2(h*.42-y0,w_/2-x0)+R.uniform(-.6,.6);L=R.uniform(18,46);m=np.zeros((h,w_),np.uint8);cv2.line(m,(int(x0),int(y0)),(int(x0+L*math.cos(a)),int(y0+L*math.sin(a))),1,1);d[m>0]-=.16
        S['gl']=cv2.resize(d,(W,H),interpolation=0)
    return S['gl']
def gelo(b,k,x0=0,x1=W):
    if k<=0:return b
    d=_gelo()[:,x0:x1];p=b[:,x0:x1];m=d<k;e=(d>=k-.035)&m;a=(np.clip((k-d)/.5,0,1)*.62+.16)[...,None]*m[...,None];o=(p*(1-a)+np.float32((150,190,255))*a);o[e]=o[e]*.45+np.float32((226,240,255))*.55;p[:]=o.astype(np.uint8);return b
def palp(b,x,y,rx,ry,c,cor=None):
    "desce a palpebra sobre um olho desenhado; sem cor, usa a pele logo abaixo do olho"
    if c<=0:return
    x0,y0,x1,y1=x-rx-6,y-ry-6,x+rx+6,y+ry+6;Y,X=np.mgrid[y0:y1,x0:x1];m=((X-x)/rx)**2+((Y-y)/ry)**2<1.12;r=b[y0:y1,x0:x1,:3];e=np.full(r.shape,cor,np.uint8) if cor else cv2.resize(b[y+ry+14:y+ry+44,x0:x1,:3].copy(),(x1-x0,y1-y0),interpolation=0)
    g=max(5,ry//6);fundo=y+ry*np.sqrt(np.clip(1-((X-x)/(rx*1.06))**2,0,1))*(.75 if c>=1 else 2*c-1)
    k=m&(Y<fundo);r[k]=e[k];k=m|(np.abs(X-x)<rx);r[k&(np.abs(Y-fundo)<g/2+1)]=(38,16,28)
    if c>=1:k=m&(Y>=fundo+g/2+1);r[k]=e[k]
def pc(t,ts):
    for q in ts:
        u=t-q
        if 0<=u<.2:return 1. if .05<=u<.14 else .55
    return 0
def mostra(b,c,M,k=1.):
    l=cv2.warpAffine(c,np.float32(M),(W,H),flags=cv2.INTER_LINEAR);m=cv2.merge([cv2.convertScaleAbs(l[...,3],alpha=k)]*3);return cv2.add(cv2.multiply(l[...,:3],m,scale=1/255),cv2.multiply(b,255-m,scale=1/255))
def respc(c,box,t,a,f=1.9,s=0):return respira(c,box,t,a,f,s)
def juntar(l,lim):
    o=l[0]
    for x in l[1:]:o=o|x
    return o
def limpa(nome,n,ms,esp=9):
    if ('lp',nome) not in S:
        f=f'{EP}l_{nome}.png'
        if not os.path.exists(f):
            m=np.zeros((H,W),np.uint8)
            for q in ms:m=cv2.max(m,CT(q)[1] if isinstance(q,str) else q)
            cv2.imwrite(f,preenche(A3(n),m,esp)[...,::-1])
        S[('lp',nome)]=cv2.imread(f)[...,::-1].copy()
    return S[('lp',nome)]
def ret(*l):
    m=np.zeros((H,W),np.uint8)
    for x0,y0,x1,y1 in l:m[y0:y1,x0:x1]=255
    return m
def faisca(b,x,y,q,n=26,sd=1,c=(255,226,150),f=520):
    if not 0<=q<.6:return
    R=random.Random(sd)
    for i in range(n):
        a=R.uniform(-3.6,.5);v=R.uniform(.3,1)*f;X=x+v*math.cos(a)*q;Y=y+v*math.sin(a)*q+900*q*q;s=R.choice([6,10,14])
        if q<.6*R.uniform(.5,1):px(b,X//6*6,Y//6*6,s,c if i%3 else (255,255,240))
def janelas(n):
    if ('jn',n) not in S:
        a=A3(n).astype(int);r,g,bb=a[...,0],a[...,1],a[...,2];m=(((r>205)&(g>85)&(bb<130))|((bb>225)&(g>145)&(r<112))).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));k,lb,st,_=cv2.connectedComponentsWithStats(m);l=[]
        for i in range(1,k):
            x,y,ww,h,ar=st[i]
            if 90<ar<4200 and h>=.7*ww and y>270 and h<130:l.append((x-3,y-3,ww+6,h+6,a[y+h//2,x+ww//2][0]>150 or a[y:y+h,x:x+ww,0].mean()>a[y:y+h,x:x+ww,2].mean()))
        S[('jn',n)]=l
    return S[('jn',n)]
def apaga(b,x,y,ww,h,k):
    p=b[max(0,y):y+h,max(0,x):x+ww];q=p.astype(int);lu=((q[...,0]>150)&(q[...,2]<150))|((q[...,2]>170)&(q[...,0]<190)&(q[...,1]>90));p[lu]=np.uint8(p[lu]*(1-k)+np.array((26,20,58))*k)
# ---- 1. Jonas e as marretas
def giro(t,t0,x0,y0,x1,y1,xf,yf,cx,cy,rot):
    "marreta sai de Jonas, bate no muro em t0 e cai na neve"
    d=.17;a=.42
    if t<t0-d or t>t0+a+9:return None
    if t<t0:u=(t-t0+d)/d;return x0+(x1-x0)*u-cx,y0+(y1-y0)*u-90*4*u*(1-u)-cy,-rot*(1-u)-60
    u=min(1,(t-t0)/a);return x1+(xf-x1)*u-cx,y1+(yf-y1)*u*u-70*4*u*(1-u)*.6-cy,-60*(1-u)+(1-u)*rot*1.2*u
def c1(t):
    f=limpa('1',1,['jonas','mar1','mar2',ret((522,866,618,936))]);c,_=CT('jonas');T=(w(1,'quebrou'),w(1,'três'),w(1,'marretas'));b=f.copy()
    for (nm,cx,cy),t0,(hx,hy) in zip((('mar1',180,1320),('mar2',440,1320)),T,((250,560),(330,800))):
        g=giro(t,t0,640,960,hx,hy,cx,cy,cx,cy,300)
        if g:b=camada(b,CT(nm)[0],g[0],g[1],1.,cx,cy,g[2])
    q3=t-T[2];jl=sum(math.exp(-(t-q)*9)*(t>=q) for q in T);pr=sum(lp(t,q-.28,q-.17)*(t<q) for q in T[:2])
    k=c.copy();k=deform(k,(480,650,740,880),lambda ux,uy:(5*np.sin(t*2.4+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(uy<.35),0*ux));palp(k,600,822,16,18,pc(t,(2.7,4.4)),(214,120,84));k=respc(k,(640,720,1000,1060),t,9,3.2)
    b=camada(b,k,16*jl-14*pr,6*jl,1,820,1390,2.6*pr-3.2*jl+.4*math.sin(t*2));puf(b,575,880,t,1.5,.3,-1.1,-.2,60)
    for t0,x,y in zip(T,(250,330,560),(560,800,950)):faisca(b,x,y,t-t0,30,int(x));po(b,t-t0,y+60,20,(150,140,210))
    for t0 in T:
        if 0<=t-t0<.07:b=cv2.add(b,np.full_like(b,70))
    tr=w(1,'risco');tm=w(1,'e') if False else w(1,'muro',1)-.35
    if t>tr-.1: # a luz corre pelo muro liso e nao acha nada
        u=(t-tr+.1)/.9;Y,X=np.mgrid[0:1300:4,0:860:4];g=np.exp(-(((X+.55*Y)-(-200+1700*u))/110.)**2)*.55*min(1,max(0,1.25-u));g=cv2.resize(g.astype(np.float32),(860,1300));g[cv2.cvtColor(f[:1300,:860],cv2.COLOR_RGB2GRAY)<34]*=.3
        xs=np.arange(860)[None,:];yy=np.arange(1300)[:,None];g*=(yy>(xs-455)*1.78+10);b[:1300,:860]=np.clip(b[:1300,:860]+g[...,None]*np.float32((150,170,255)),0,255).astype(np.uint8)
    neve(b,t,60,210,-70);e=lp(t,tm,tm+.9);s=sum(sac(t-q,20,.28) for q in T)
    z=1.32-.06*lp(t,0,.5)+.30*lp(t,T[2]-.05,T[2]+.12)*(1-e)-.22*e;return cam(b,430+250*lp(t,T[2]-.1,T[2]+.12)*(1-e)-60*e,850+40*lp(t,T[2]-.1,T[2]+.1)*(1-e)-230*e,z,s,s*.6)
# ---- 2. O inverno
def c2(t):
    s=A3(2);b=s.copy();ti,tc=w(2,'inverno'),w(2,'começou');R=random.Random(6)
    for x,y in ((178,900),(48,775),(78,1160),(243,1090),(843,985),(1030,815),(1036,1120),(750,725)):
        if x!=48:puf(b,x,y-12,t,2.6,(x*.37)%1,.35,-1.5,62,(120,112,200),.55*(1-.8*lp(t,tc,tc+1.4)))
    for i,(x,y,ww,h,o) in enumerate(janelas(2)):
        t0=tc-.1+1.35*(y-420)/1000+R.uniform(-.15,.15);k=lp(t,t0,t0+.1);fz=1 if t<t0-.25 else (1 if int(t*22)%2 else .25)
        if k>0 or fz<1:apaga(b,x,y,ww,h,max(k,1-fz))
        glow(b,x+ww/2,y+h/2,int(max(ww,h)*2.6)//8*8+8,(255,130,40) if o else (50,130,255),.42*(1-k)*fz*fl(t,i))
    fr=lp(t,tc-.2,DU[2]);kf=np.float32([[1-.22*fr,0,0],[0,1-.05*fr,0.05*fr],[0.02*fr,0,1+.05*fr]]);b=cv2.transform(b,kf)
    n=lp(t,.2,ti+.5);neve(b,t,int(40+110*n),240+300*n,-60-260*n);tela.neblina(b,t*2.2+3)
    b=cam(b,540-20*math.sin(t),60+840*ez(t/(tc+.4)),1.42-.36*lp(t,.3,tc+.8)+.03*max(0,t-tc))
    gelo(b,-.1+.52*lp(t,w(2,'congelar')-.45,DU[2]-.2))
    a=1-lp(t,tc-.1,tc+.15)
    if a>0:placa(b,[],t,0);b[:620]=(b[:620]*(1-.4*a*np.linspace(1,0,620)[:,None,None])).astype(np.uint8);cen(b,tt('EPISÓDIO','px700',34,CL,3),540,210,a);cen(b,tt('3','ps',56,Y2,3),540,345-(20 if t<.12 else 0),a)
    return b
# ---- 3. Aldrava sem machado
def c3(t):
    s=A3(3);b=s.copy();tf,tn,tm,tl=w(3,'fogo'),w(3,'não'),w(3,'machado'),w(3,'lenha');viv=1-.75*lp(t,tl,tl+.5)
    f=lp(t,tn-.1,tn+.3)*(1-lp(t,tl+.15,tl+.4));tre=math.sin(t*46)*f;solta=sac(t-tl-.15,26,.4)
    # o velho puxa o galho: braco, ombro e galho vergam juntos
    b=deform(b,(270,560,1050,820),lambda ux,uy:(tre*3*np.sin(np.pi*ux)*np.sin(np.pi*uy),(-26*f*np.sin(np.pi*np.clip((ux-.05)/.6,0,1))+solta*.6+2*tre)*np.sin(np.pi*uy)))
    b=deform(b,(150,280,880,720),lambda ux,uy:(4*tre*np.sin(np.pi*ux)*np.sin(np.pi*uy),(-15*f+6*math.sin(t*2))*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
    m=math.sin(t*13);b=deform(b,(615,1040,880,1200),lambda ux,uy:(9*m*np.sin(np.pi*ux)*np.sin(np.pi*uy),-7*m*np.sin(np.pi*ux)*np.sin(np.pi*uy)*np.sign(ux-.5)))
    b=deform(b,(0,620,320,1130),lambda ux,uy:(3.2*math.sin(t*34)*np.sin(np.pi*ux)*np.sin(np.pi*uy),5*math.sin(t*2.1)*np.sin(np.pi*ux)*np.sin(np.pi*uy)));b=respira(b,(780,690,1080,1300),t,6,2.3,1)
    palp(b,911,905,18,13,pc(t,(.9,3.3)),(222,128,88));palp(b,238,832,14,12,pc(t,(1.6,4.1)),(196,118,92));src=b.copy();flama(b,src,588,1205,1296,40,t,1,12)
    if viv<1:p=b[1200:1292,555:620];m_=(p[...,0]>200);p[m_]=np.uint8(p[m_]*(.25+.75*viv))
    glow(b,585,1280,420,(255,120,40),(.55*fl(t)+.35*(lp(t,tf-.1,tf+.1)-lp(t,tf+.3,tf+.8)))*viv)
    for i,(x,y,r) in enumerate(((105,300,230),(378,332,120),(1036,440,130),(845,490,90))):glow(b,x,y,r,(255,150,50),.3*fl(t,i))
    puf(b,905,960,t,2.3,.1,-1,.1,52);puf(b,185,890,t,2.6,.5,-.9,.2,50);puf(b,585,560,t,1.1,.2,-.6,-.2,60,k0=.6*f);neve(b,t,70,230,-90)
    if t<tn-.12:u=lp(t,0,tn);return cam(b,560+20*u,1190-90*u,1.95-.35*u)
    q=t-tn+.12;b=cam(b,585,570,1.62+.10*q,2*tre+sac(t-tl-.15,14,.3),tre)
    return b if t<tl+.1 else cam(b,540,960+60*lp(t,tl+.1,DU[3]),1)
# ---- 4. Norvao sem brasa
def c4(t):
    if 's4' not in S: # tira o bafo desenhado, que agora e animado
        a=A3(4).copy();p=a.astype(int);m=(p.min(2)>62);m[:,:458]=False;m[:,590:]=False;m[:784]=False;m[862:]=False;m=cv2.dilate(m.astype(np.uint8),np.ones((13,13)))>0;m[:,596:]=False;y,x=np.nonzero(m);q=a.copy();a[y,x]=q[885+(y-784)%90,440+(x-458)%80];S['s4']=a
    s=S['s4'];b=s.copy();tf,tm,tb,ta,tg=w(4,'ferro'),w(4,'mas'),w(4,'brasa'),w(4,'acender'),w(4,'forja')
    for i,(x0,y0,x1,y1) in enumerate(((315,370,470,590),(460,400,570,595),(560,430,665,570),(750,410,895,650),(905,400,1045,675))):
        a=9*math.sin(t*3+i*1.4)*(.35+math.exp(-abs(t-tf)*3));b=deform(b,(x0,y0,x1,y1),lambda ux,uy:(a*uy*np.clip((1-uy)*8,0,1)*np.sin(np.pi*ux),0*ux))
    b=deform(b,(830,700,1080,1110),lambda ux,uy:(12*np.sin(t*1.9+uy*3.2)*uy*np.clip((1-uy)*6,0,1)*np.sin(np.pi*ux),0*ux));b=respira(b,(560,820,1080,1500),t,8,2.1)
    m=math.sin(t*11)*(math.sin(t*1.7)>-.4);b=deform(b,(525,845,700,1010),lambda ux,uy:(0*ux,9*m*np.sin(np.pi*uy)*np.sin(np.pi*ux)*np.where(ux<.42,1,-1)*np.clip(np.abs(ux-.42)*8,0,1)))
    b=deform(b,(500,540,880,800),lambda ux,uy:(4*np.sin(t*2+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(uy<.5),0*ux));palp(b,646,781,21,18,pc(t,(1.1,2.9,4.6)),(240,150,104))
    puf(b,598,840,t,1.45,.25,-1.6,-.35,62)
    q=t-tf # reflexo correndo no fio dos machados
    if 0<q<.7:
        for x,y in ((765,470),(920,480)):
            Y=int(y-50+110*q/.7);glow(b,x+8,Y,80,(190,215,255),1.1*(1-q/.7));px(b,x+2,Y,12,(255,255,255))
    q=t-ta # uma fagulha tenta pegar e morre
    ks=(math.sin(q*30)*.25+.75)*lp(q,0,.08)*(1-lp(q,.45,.75)) if q>0 else 0;glow(b,130,900,330,(255,110,40),1.0*ks);glow(b,130,905,90,(255,200,110),1.3*ks);faisca(b,130,900,q,16,5,(255,170,80),260)
    if q>.5:puf(b,130,880,q-.5+.02,2.2,0,.2,-1.3,70,(110,100,150),.6)
    glow(b,850,90,330,(90,130,255),.25);R=random.Random(4)
    for i in range(18):x=700+(R.uniform(0,260)+t*20)%260;y=(R.uniform(0,900)+t*R.uniform(50,90))%900+230;px(b,(x-.35*(y-230)*.5)//6*6,y//6*6,6,(170,190,255))
    if t<tm-.06:return cam(b,800-40*lp(t,0,tm),520,1.78-.10*t)
    if t<ta-.1:return cam(b,630,860,1.62+.08*(t-tm))
    e=ez((t-ta-.5)/1.2);return cam(b,150+390*e,860+60*e,1.85-.80*e)
# ---- 5. Os dois irmaos
def jan5():
    if 'j5' not in S:
        a=A3(5);f=a.copy();g=np.random.default_rng(2).normal(0,1,(H//10+1,W//10+1))
        for x0,x1 in ((72,432),(645,1012)):
            col=np.median(a[335:420,x0:x1].astype(np.float32),0);col=cv2.GaussianBlur(col[None],(31,1),0)[0];h=1140-400;sh=np.linspace(1,.55,h)[:,None,None];r=col[None]*sh*(1+.07*cv2.resize(g,(W,H),interpolation=0)[400:1140,x0:x1,None]);r=np.clip(r,0,255).astype(np.uint8)
            m=np.zeros((H,W),bool);m[415:1140,x0:x1]=True;M=cv2.dilate(CT('iria' if x0<500 else 'noro')[1],np.ones((25,25),np.uint8))>0;u=m&M;t_=f.copy();t_[400:1140,x0:x1]=r;f[u]=t_[u]
        # peitoril de neve fica na frente
        p=a.astype(int);sn=((p[...,2]>150)&(p[...,1]>105));sn[:1088]=False;sn[1128:]=True;S['j5']=(f,sn)
    return S['j5']
def vira(c,xc,u):
    "gira a pessoa sobre o proprio eixo; u de 0 a 1"
    k=math.cos(math.pi*u);k=max(.12,abs(k))*(1 if k>=0 else -1);return [[k,0,xc*(1-k)],[0,1,-14*math.sin(math.pi*u)]]
def c5(t):
    f,sn=jan5();a=A3(5);b=f.copy();ti,tci,tn,tcn=w(5,'Íria'),w(5,'congelar'),w(5,'Noro'),w(5,'mesma');tp=w(5,'ajuda')
    for x,cc,r in ((245,(255,130,40),330),(840,(50,120,255),330)):glow(b,x,360,r,cc,.22*fl(t,x))
    ui=lp(t,tp-.1,tp+.18)-lp(t,ti-.12,ti+.14);un=lp(t,tp,tp+.28)-lp(t,tn-.12,tn+.14)
    c=CT('iria')[0].copy();c=respc(c,(60,740,430,1100),t,7,1.9);c=deform(c,(110,430,430,720),lambda ux,uy:(5*np.sin(t*2+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(ux>.35),0*ux));palp(c,205,577,28,14,pc(t,(1.0,ti+.5,tci+.4,tn+1)),(238,156,112))
    n=CT('noro')[0].copy();n=respc(n,(650,700,1040,1100),t,8,1.7,1);n=deform(n,(645,425,850,700),lambda ux,uy:(5*np.sin(t*1.8+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy),0*ux));palp(n,872,563,21,12,pc(t,(1.5,3.1,tn+.6)),(214,136,104))
    tri=2.5*math.sin(t*40)*lp(t,tci,tci+.3)*(t<tn);trn=2.5*math.sin(t*40)*lp(t,tcn,tcn+.3)
    l=b.copy();M=vira(c,247,ui);M[0][2]+=tri;l=mostra(l,c,M);M=vira(n,842,un);M[0][2]+=trn;l=mostra(l,n,M);x=np.arange(W)
    ok=((x>=74)&(x<432))|((x>=645)&(x<1008))
    if ui<.02:ok|=x<432
    if un<.02:ok|=x>=645
    b=np.where((ok[None,:]&~sn)[...,None],l,np.where(sn[...,None],a,b)).astype(np.uint8);b=np.ascontiguousarray(b)
    if ui<.5:puf(b,120,622,t,1.9,.2,-.8,-.25,48)
    else:puf(b,376,622,t,1.9,.2,.5,-.25,44)
    if un<.5:puf(b,950,620,t,2.1,.6,.8,-.25,48)
    else:puf(b,735,620,t,2.1,.6,-.5,-.25,44)
    gelo(b,-.05+.50*lp(t,tci-.1,tn+.2),0,540);gelo(b,-.05+.50*lp(t,tcn-.1,DU[5]-.2),540,1080)
    neve(b,t,70,210,-40);z1=lp(t,ti-.1,ti+.12)*(1-lp(t,tn-.12,tn+.08));z2=lp(t,tn-.12,tn+.08)*(1-lp(t,DU[5]-1.0,DU[5]-.5))
    return cam(b,540-290*z1+290*z2,760-120*max(z1,z2),1.10+.02*t*(z1+z2<.5)+.72*max(z1,z2)+.04*z1*(t-ti)+.04*z2*(t-tn))
# ---- 6. Bento procura
def c6(t):
    fr=ret((878,462,904,608));f=limpa('6',6,['braco6','lant6']);tb,ts,tl,tp,tc,tq,ta,tf=w(6,'Bento'),w(6,'saiu'),w(6,'lanterna'),w(6,'passou'),w(6,'cada'),w(6,'pedra'),w(6,'até'),w(6,'fresta')
    if 'f6' not in S:
        g=f.copy();g[455:615,872:910]=np.hstack([f[455:615,850:869],f[455:615,912:931]]);S['f6']=g
    b=S['f6'].copy();k=lp(t,tf-.05,tf+.35)
    if k>0:h=int(470+134*k);b[466:h,876:906]=A3(6)[466:h,876:906]
    # braco apalpa pedra por pedra ate parar na certa
    P=[(0,0,0),(tp,0,0),(tp+.18,-11,1),(tp+.42,-11,0),(tc-.12,9,1),(tc+.12,9,0),(tq+.22,-12,1),(tq+.4,-12,0),(ta+.05,12,1),(ta+.3,12,0),(tf-.3,0,1),(tf-.1,0,0)];tt_=[p[0] for p in P];rot=float(np.interp(t,tt_,[p[1] for p in P]));up=float(np.interp(t,tt_,[p[2] for p in P]))
    if t<tp:rot=12;up=1-lp(t,tp-.15,tp);rot=12*(1-lp(t,tp-.2,tp))
    b=respira(b,(60,560,640,900),t,8,2.);b=deform(b,(240,360,680,560),lambda ux,uy:(6*np.sin(t*2.4+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy),0*ux));b=deform(b,(0,560,220,1300),lambda ux,uy:(9*np.sin(t*2+uy*4)*np.sin(np.pi*uy)*(1-ux),0*ux))
    palp(b,551,614,19,21,pc(t,(.9,2.6,4.9,6.3)),(236,140,92));b=camada(b,CT('braco6')[0],-26*up,-6*up,1,600,790,rot)
    for i,q in enumerate((tp+.45,tc+.18,tq+.4,ta+.3)):po(b,t-q,(560,700,600,730)[i],7,(150,140,200))
    sw=(9*math.exp(-max(0,t-ts)*.6)+2.5)*math.sin(t*4.2) if t>ts-.4 else 3*math.sin(t*3);b=camada(b,CT('lant6')[0],0,0,1,395,835,sw)
    lx=395+sw*-3.5;glow(b,lx,1030,430,(255,150,60),.42*fl(t));glow(b,lx,1030,130,(255,220,150),.35*fl(t,2));glow(b,820,560,300,(255,140,60),.18*fl(t,1));puf(b,600,705,t,2.1,.4,.6,-.3,50)
    if k>0:glow(b,890,535,260,(255,190,110),.9*k*(1-.55*lp(t,tf+.3,tf+.9)));po(b,t-tf,610,16,(170,150,190))
    neve(b,t,70,200,-60)
    if t<ts-.08:return cam(b,520,590,2.0-.06*t)
    if t<tp-.12:u=t-ts;return cam(b,400+20*u,1000-60*u,1.75-.12*u)
    e=ez((t-tf+.25)/.9);y=np.interp(t,tt_,[-p[1]*4 for p in P]);return cam(b,690+190*e,650+y*(1-e)-100*e,1.38+.95*e+.04*max(0,t-tf),sac(t-tf,7,.25))
# ---- 7. O olho
def c7(t):
    a=A3(7);tr,tl,to,ta,te=w(7,'rosto'),w(7,'outro'),w(7,'olho'),w(7,'olhando'),w(7,'ele',1)
    if 'f7' not in S:
        m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32([(486,0),(582,0),(586,300),(600,480),(596,600),(578,800),(545,1300),(500,1300),(478,850),(455,740),(432,640),(422,560),(424,480),(462,360),(478,120)])],255);S['f7']=m
    m=S['f7'];b=a.copy();k=.05+.95*lp(t,tl,to+.1);r=b[120:800,415:605];mm=m[120:800,415:605]>0;b=deform(b,(440,180,590,640),lambda ux,uy:(5*np.sin(t*1.7+uy*3)*np.sin(np.pi*uy)*(ux<.5)*np.sin(np.pi*ux),0*ux))
    # iris passeia e trava em quem olha
    ix=(0 if t<to else 13*math.sin((t-to)*5.2)*(1-lp(t,ta-.1,ta+.1)));b=deform(b,(458,556,600,656),lambda ux,uy:(ix*np.clip(np.sin(np.pi*np.clip(ux*1.1,0,1)),0,1)**.6*np.clip(np.sin(np.pi*uy),0,1)**.5,0*ux))
    ab=lp(t,to-.05,to+.14)-(1 if .05<t-ta-.35<.14 else 0) # palpebra
    if ab<1:
        E=np.zeros((H,W),np.uint8);cv2.fillPoly(E,[np.int32([(452,606),(476,574),(520,550),(560,543),(596,543),(596,658),(545,674),(500,668),(462,642)])],1);X=np.arange(W)[None,:];Y=np.arange(H)[:,None];E=(E>0)&(m>0);o_=max(0,ab);yl=(655-26*((X-528)/70.)**2)*(1-o_)+540*o_;q=E&((Y<yl)|(o_<.05));sk=cv2.resize(a[676:716,462:592],(150,130),interpolation=0);T_=np.zeros_like(b);T_[540:670,450:600]=sk;b[q]=np.uint8(T_[q]*(.80+.12*np.clip((Y-540)/110.,0,1)*np.ones_like(X))[q][:,None]);b[E&(np.abs(Y-yl)<7)]=(34,12,20)
    r=b[100:820,400:620];mk=(m[100:820,400:620]>0);r[mk]=np.uint8(r[mk]*k)
    wl=.72+.28*lp(t,0,tr);fl_=fl(t);g=b.copy();b=esc(b,wl);glow(b,520,620,640,(255,130,50),.16*fl_+.05*math.sin(t*2));b[m>0]=g[m>0]
    if t>ta:glow(b,540,590,150,(255,200,120),.35*lp(t,ta,ta+.3)*fl(t,3))
    for dd in (0,):puf(b,700,1130,t,2.0,.15,-.5,-.9,110,(200,170,200),.38)
    neve(b,t,16,120,-20,9);hb=sum(max(0,1-abs(t-q)/.09) for q in (to+.02,to+.92,to+1.82,to+2.6))
    z=1.0+.42*lp(t,0,tr+.25)+.05*max(0,t-tr)+.55*lp(t,to-.05,to+.2)+.10*lp(t,te-.2,DU[7])+.03*hb;return cam(b,525,760-160*lp(t,tr,to),z,1.5*math.sin(t*1.7),2*math.sin(t*2.3))
# ---- 8. O pedido
def icone(n):
    if ('ic',n) not in S:
        if n=='brasa':x0,y0,x1,y1=676,672,806,770;a=A3(9)[y0:y1,x0:x1];p=a.astype(int);m=((p[...,0]>190)&(p[...,0]-p[...,2]>110)).astype(np.uint8)*255;m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((11,11),np.uint8)),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));z=1.4
        else:
            m=corta('mach4',4,[[(755,430),(800,440),(830,425),(835,390),(858,390),(860,420),(880,425),(885,480),(870,500),(885,630),(862,632),(845,495),(815,500),(795,532),(765,500)]])[1];x0,y0,x1,y1=745,380,895,645;a=A3(4)[y0:y1,x0:x1];a=cv2.convertScaleAbs(a,alpha=1.5,beta=14);m=m[y0:y1,x0:x1];z=.80
        k=np.dstack([a,m]);S[('ic',n)]=cv2.resize(k,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else 0)
    return S[('ic',n)]
def balao(b,x,y,n,t,t0,t1,cor,lado):
    if not t0<t<t1:return
    q=t-t0;z=(1.15 if q<.08 else 1)*(1-lp(t,t1-.12,t1));y=int(y+5*math.sin(t*4));l=int(118*z)
    if l<20:return
    for d,c in ((12,(16,8,28)),(6,cor),(0,(246,240,255))):
        cv2.rectangle(b,(x-l-d+14,y-l-d),(x+l+d-14,y+l+d),c,-1);cv2.rectangle(b,(x-l-d,y-l-d+14),(x+l+d,y+l+d-14),c,-1)
        for i in range(3):cv2.rectangle(b,(x+lado*(40+i*14)-18+i*4-(d if d else 0),y+l+i*14-2),(x+lado*(40+i*14)+18-i*4+(d if d else 0),y+l+i*14+14+(d if d else 0)),c,-1)
    im=icone(n)
    if n=='brasa':glow(b,x,y,90,(255,120,40),.0)
    cola(b,im,x-im.shape[1]//2,y-im.shape[0]//2+3*math.sin(t*9))
def R8(i,t):return math.sin(i*5.1+int(t*12)*1.7)*.35
def c8(t):
    b=A3(8).copy();te,tb,ti,tm,ts,td,tt_=w(8,'ela'),w(8,'brasa'),w(8,'ele'),w(8,'machado'),w(8,'se'),w(8,'descobrisse'),w(8,'traidores');falaR=te<t<tb+.55;falaB=ti<t<tm+.55;mv=abs(math.sin(t*15))
    b=respira(b,(0,600,470,1000),t,7,2.);b=respira(b,(640,680,1080,1150),t,7,1.8,1);b=deform(b,(870,560,1080,900),lambda ux,uy:(7*np.sin(t*2+uy*3)*uy*np.sin(np.pi*uy)*np.sin(np.pi*ux),0*ux));b=deform(b,(130,390,520,640),lambda ux,uy:(5*np.sin(t*2.2+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(uy<.6),0*ux))
    if falaR:b=deform(b,(655,680,735,760),lambda ux,uy:(0*ux,-9*mv*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(uy-.2)*2));b=deform(b,(598,665,700,800),lambda ux,uy:(5*math.sin(t*9)*np.sin(np.pi*uy)*np.sin(np.pi*ux),0*ux))
    if falaB:b=deform(b,(395,680,470,755),lambda ux,uy:(0*ux,-9*mv*np.sin(np.pi*ux)*np.sin(np.pi*uy)*(uy-.2)*2));b=deform(b,(410,665,512,800),lambda ux,uy:(5*math.sin(t*9)*np.sin(np.pi*uy)*np.sin(np.pi*ux),0*ux))
    palp(b,427,637,18,20,pc(t,(1.0,2.7,ts+.1,td+.5)),(238,146,96));palp(b,703,641,19,18,pc(t,(.75,2.2,3.7,ts+.2,td+.6)),(244,156,110));src=b.copy();esc_=lp(t,tt_-.1,tt_+.25)
    if falaR or falaB: # o cochicho atravessa a fresta
        u=(t*1.6)%1;x=(640-190*u) if falaR else (450+190*u);glow(b,x,671,60,(255,200,120),1.2*math.sin(math.pi*u))
    lu=fl(t)*(1-.75*esc_);p=b[1210:1360,40:195];mm=p[...,0]>190;p[mm]=np.uint8(p[mm]*(1-.6*esc_));glow(b,118,1290,330,(255,150,60),.45*lu);glow(b,550,671,70,(255,190,100),.5*fl(t,2))
    q=(t-ts+.1)/(tt_-ts+.2) # a ronda passa atras com a tocha
    if q>0:
        b=esc(b,1-.30*lp(t,ts-.1,ts+.3)-.18*esc_)
        x0=-200+1500*q
        if 'v8' not in S:
            m=cv2.max(corta('bento8',8,[[(0,590),(130,570),(140,480),(240,430),(350,395),(470,440),(520,500),(515,680),(500,780),(470,860),(420,1000),(430,1100),(380,1300),(360,1360),(0,1390)]])[1],corta('runa8',8,[[(600,680),(610,560),(700,460),(800,435),(900,480),(990,600),(1080,720),(1080,1330),(800,1360),(640,1180),(690,1000),(650,850),(605,740)]])[1]);m[60:,455:635]=255;S['v8']=m>0
        c=b.copy();y0=330+8*math.sin(t*9);glow(b,x0,y0,420,(255,120,50),.95*fl(t,5)*(q<1.1));glow(b,x0,y0,110,(255,210,130),1.1*fl(t,6)*(q<1.1))
        for i in range(12):px(b,(x0+R8(i,t)*(20+3*i))//8*8,(y0+20-14*i*fl(t,i))//8*8,24-(i//3)*5,((255,240,170),(255,180,60),(255,110,30))[min(2,i//4)])
        b[S['v8']]=c[S['v8']]
    if esc_>0:b=cv2.transform(b,np.float32([[1+.25*esc_,0,.06*esc_],[0,1-.32*esc_,0],[0,0,1-.18*esc_]]))
    neve(b,t,60,170,-40);j=sac(t-tt_,16,.35)
    if t<ti-.08:b=cam(b,770,740,1.72+.05*t);balao(b,330,470,'brasa',t,tb-.25,ti-.1,(255,140,50),1);return b
    if t<ts-.1:b=cam(b,300,740,1.72+.05*(t-ti));balao(b,790,470,'machado',t,tm-.15,ts-.12,(90,150,255),-1);return b
    return cam(b,540,760,1.02+.05*(t-ts)+.12*esc_,j,j*.5)
# ---- 9. A troca
def f9():
    if 'f9' not in S:
        a=A3(9);f=a.copy();y0,y1=618,1062;X=np.linspace(0,1,W)[None,:,None];Y=np.linspace(0,1,y1-y0)[:,None,None];c=np.float32((20,6,26))*(1-X)+np.float32((5,4,40))*X;g=np.random.default_rng(1).normal(0,1,(H//10+1,W//10+1));v=c*(.7+.6*Y)*(1+.10*cv2.resize(g,(W,H),interpolation=0)[y0:y1,:,None]);m=cv2.max(CT('esq9')[1],CT('dir9')[1]);m=cv2.dilate(m,np.ones((19,19),np.uint8));m[1046:]=0
        u=np.zeros((H,W),bool);u[618:1046]=True;v2=f.copy();v2[y0:y1]=np.clip(v,0,255);p=a.astype(int);sp=((p[...,0]>200)&(p[...,1]>80)&(p[...,2]<90));sp[:620]=False;sp[:,:805]=False;sp[720:]=False;sp=cv2.dilate(sp.astype(np.uint8),np.ones((15,15)))>0;u&=(m>0)|sp|(a.max(2)<88);f[u]=v2[u];f[1038:1066,276:412]=a[1038:1066,100:236]
        q=a[560:622].copy();f[575:622,0:70]=a[530:577,0:70];S['f9']=f
    return S['f9']
def c9(t):
    b=f9().copy();tb,tp,tm,tq,ts,to,tz=w(9,'brasa'),w(9,'passou'),w(9,'machado'),w(9,'passou',1),w(9,'segundo'),w(9,'mãos'),w(9,'soltaram')
    e=1-(1-lp(t,tb-.35,tp+.1))**2;d=1-(1-lp(t,tm-.35,tq+.1))**2;ju=lp(t,ts,to+.2);ca=1-.7*ju;xe=-860*(1-e)+6*math.sin(t*2.3)*ca-6+4*ju;ye=5*math.sin(t*3.1)*ca+9*ju;xd=930*(1-d)-5*math.sin(t*2.1)*ca+4-6*ju;yd=5*math.sin(t*2.7+1)*ca-7*ju
    c=CT('dir9')[0]
    if ju>0:c=deform(c,(455,890,665,1015),lambda ux,uy:(0*ux,7*math.sin(t*3)*ju*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
    b=camada(b,c,xd,yd,1,1080,900,1.2*math.sin(t*1.7)*ca+6*(1-d));b=camada(b,CT('esq9')[0],xe,ye,1,0,800,-1.2*math.sin(t*1.9)*ca-6*(1-e))
    ex,ey=742+xe,722+ye;k=fl(t)*(.8+.25*math.sin(t*7));glow(b,ex,ey,300,(255,110,40),.75*k);glow(b,ex,ey,90,(255,220,130),.6*k)
    R=random.Random(5)
    for i in range(26): # brasinhas presas ao tempo da cena
        tt_=t if t<ts else ts+(t-ts)*.3;u=(tt_*R.uniform(.5,.9)+i/26)%1
        if ex>0:px(b,(ex+R.uniform(-60,60)+90*u*math.sin(i)+26*math.sin(tt_*3+i))//6*6,(ey-40-440*u)//6*6,R.choice([6,8,12]),(255,int(200-110*u),int(110-80*u)))
    q=t-tq
    if 0<q<.6:Y=960+int(80*q/.6);glow(b,300+xd,Y,110,(200,220,255),1.1*(1-q/.6))
    for q0 in (to-.05,to+.75,tz+.05,tz+.85):
        for dd,am in ((0,1),(.18,.6)):
            u=t-q0-dd
            if 0<=u<.45:glow(b,520,850,330,(255,190,110),.55*am*(1-u/.45))
    n=lp(t,ts-.1,to);v=np.clip(np.hypot((np.arange(W)[None,::4]-540)/620,(np.arange(H)[::4,None]-850)/760),0,1.4);v=cv2.resize((1-.62*n*np.clip(v-.45,0,1)).astype(np.float32),(W,H));b=(b*v[...,None]).astype(np.uint8)
    neve(b,t if t<ts else ts+(t-ts)*.3,22,150,-20,4)
    return cam(b,540-40*(1-e)+0*d,800+40*n,1.10+.03*lp(t,0,tq)+.52*n+.02*max(0,t-to),sac(t-tp-.05,7,.2)-sac(t-tq-.05,9,.2))
# ---- 10. As luzes voltam
def d10():
    if 'd10' not in S:
        a=A3(10);p=a.astype(int);r,g,bb=p[...,0],p[...,1],p[...,2];pol=np.zeros((H,W),np.uint8);cv2.fillPoly(pol,[np.int32([(205,1112),(165,1060),(205,960),(195,860),(205,700),(215,560),(225,430),(320,430),(350,560),(345,700),(338,860),(348,985),(312,1010),(330,1110)])],1)
        fg=((r>185)&(r-bb>105)&(pol>0)).astype(np.uint8)*255;fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));ch=((r>170)&(r-bb>80)).astype(np.uint8)*255;ch[372:]=0;ch[:,:880]=0
        dd=preenche(a,cv2.max(fg,ch),3).astype(np.float32);lum=dd.mean(2,keepdims=True);e=dd*.30+lum*np.float32((.16,.15,.34));q=p.copy();of=((r>150)&(r-bb>60));of[:640]=False;of[1420:]=False;of[:,:640]=False;e[of]=lum[of]*np.float32((.13,.10,.26))
        S['d10']=(np.clip(e,0,255).astype(np.uint8),np.dstack([a,fg]));Y,X=np.mgrid[0:H,0:W].astype(np.float32);n=cv2.resize(np.random.default_rng(3).random((60,34)).astype(np.float32),(W,H),interpolation=0)*110;li=preenche(a,cv2.max(fg,ch),3);cv2.fillPoly(li,[np.int32([(125,851),(152,856),(151,866),(143,866),(125,862)])],(250,142,92));cv2.polylines(li,[np.int32([(127,853),(133,861),(143,864),(151,858)])],False,(60,18,26),3);S['w10']=np.clip((X-(545-10-.115*np.clip(Y-240,0,None)))/(20+.23*np.clip(Y-240,0,None)),0,1);S['r10']=(np.hypot(X-895,Y-940)+n*.5,np.hypot(X-265,Y-900)+n*.5,li)
    return S['d10'],S['r10']
def c10(t):
    (e,fg),(rf,rb,li)=d10();ta,tc,tn=w(10,'acendeu'),w(10,'cresceu'),w(10,'ninguém');b=e.copy();kf=max(0,t-ta+.05);kb=max(0,t-tc+.1);x=np.arange(W)[None,:];Y=np.arange(H)[:,None];mu=540+0*Y
    wd=S['w10'];g=np.zeros((H,W),np.float32)
    if kf>0:g+=np.clip((1500*kf**.8-rf)/130,0,1)*wd
    if kb>0:g+=np.clip((1500*kb**.8-rb)/130,0,1)*(1-wd)
    if kf>0:g=(np.minimum(g,1)*8).round()/8;g=g[...,None].astype(np.float32);b=(e*(1-g)+li*g).astype(np.uint8)
    l=janelas(10)
    for i,(X,Yy,ww,h,o) in enumerate(l):
        if Yy>720 or (150<X<360 and Yy>420) or X>860 and Yy<400 and X<1000:continue
        t0=tn-.1+(i*7%len(l))/len(l)*.9;k=1-lp(t,t0,t0+.1)
        if k>0:apaga(b,X,Yy,ww,h,k*.9)
        else:glow(b,X+ww/2,Yy+h/2,int(max(ww,h)*2.4)//8*8+8,(255,140,50) if o else (60,130,255),.40*fl(t,i)+.9*max(0,1-(t-t0-.1)/.3))
    # povo se mexe: esfrega as maos e pula quando esquenta
    am=5+11*lp(t,tn,tn+.3)
    for i,(x0,y0,x1,y1) in enumerate(((0,740,200,1000),(0,900,165,1280),(345,690,480,900),(350,870,480,1200),(85,1070,240,1320),(240,1090,410,1360),(50,690,200,770))):u=am*abs(math.sin(t*(5+.4*i)+i*1.3));b=deform(b,(x0,y0,x1,y1),lambda ux,uy:(0*ux,u*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
    # fogueira cresce da brasa ate passar do telhado
    g=.16+.05*math.sin(t*9)+(1.10*lp(t,tc-.05,tc+.32)-.24*lp(t,tc+.32,tc+.6)) if t>tc-.05 else .16+.03*math.sin(t*9);g=max(.12,g*(1+.03*math.sin(t*8)));sx=min(1.,.45+.6*g)
    q=deform(fg,(150,430,390,1112),lambda ux,uy:(13*np.sin(int(t*14)/14*9+np.floor(uy*9)*.9)*(1-uy)*np.sin(np.pi*ux),0*ux));b=mostra(b,q,[[sx,0,265*(1-sx)],[0,g,1108*(1-g)]]);glow(b,265,1100-260*g,int(200+380*g)//20*20,(255,130,40),(.25+.45*min(1,g))*fl(t))
    if kf>0:
        s=b.copy();flama(b,s,895,880,985,72,t,3,9);k=lp(t,ta-.05,ta+.12);glow(b,895,930,420,(255,130,40),k*(.5*fl(t,2)+1.0*max(0,1-kf/.4)));R=random.Random(7)
        for i in range(54):
            u=(t*R.uniform(.35,.7)+i/54)%1
            if u<kf*.9:px(b,(940+R.uniform(-24,24)+(50+90*u)*math.sin(i+u*5)*u)//6*6,(372-430*u)//6*6,R.choice([6,8,12]),(255,int(210-120*u),60))
    if kb>0:
        R=random.Random(9)
        for i in range(44):
            u=(t*R.uniform(.4,.8)+i/44)%1
            if u<kb:px(b,(265+R.uniform(-60,60)+120*u*math.sin(i+u*4))//6*6,(900-820*u)//6*6,R.choice([6,8,12]),(255,int(200-110*u),50))
    neve(b,t,60,150,-30);f1=lp(t,.1,ta)*(1-lp(t,tc-.35,tc-.1));f2=lp(t,tc-.35,tc-.1)*(1-lp(t,tn-.1,tn+.7))
    return cam(b,540+290*f1-290*f2,800+110*f1+40*f2-20*lp(t,tn,DU[10]),1.08+.62*f1+.50*f2,0,sac(t-ta,9,.25)+sac(t-tc,11,.3))
# ---- 11. Sem marca nenhuma
def marcas():
    if 'mk' not in S:
        R=random.Random(3);l=[]
        m=np.zeros((H,W),np.uint8) # martelo: tres amassados com lascas
        for x,y,r in ((760,300,46),(900,250,38),(850,370,30)):
            cv2.circle(m,(x,y),r,255,10)
            for i in range(7):a=i*.9+R.random();cv2.line(m,(int(x+r*math.cos(a)),int(y+r*math.sin(a))),(int(x+r*1.9*math.cos(a+.15)),int(y+r*1.9*math.sin(a+.15))),255,8)
        l.append(m);m=np.zeros((H,W),np.uint8) # ferro: riscos
        for i in range(5):x=705+i*52+R.randint(-8,8);cv2.line(m,(x+70,940+R.randint(-30,10)),(x-40,1130+R.randint(-20,30)),255,11)
        l.append(m);h=CT('braco11')[1].copy();h[800:]=0;h=cv2.erode(h,np.ones((9,9),np.uint8));el=np.zeros_like(h);cv2.ellipse(el,(860,600),(200,205),0,0,360,255,-1);h&=el;l.append(desl(h,0,-22).astype(np.uint8)*255) # mao
        S['mk']=[cv2.resize(cv2.resize(q,(W//8,H//8),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)>90 for q in l]
    return S['mk']
def c11(t):
    f=limpa('11',11,['braco11','lant11']);b=f.copy();tm,tf,tx,ta,tn=w(11,'martelo'),w(11,'ferro'),w(11,'mão'),w(11,'Aquele'),w(11,'nenhuma');tt0=w(11,'Todo');M=marcas();ap=lp(t,ta,ta+.45)
    for i,(m,t0) in enumerate(zip(M,(tm,tf,tx))):
        k=lp(t,t0-.05,t0+.08)*(1-ap)
        if i==2:k*=1
        if i==1:k*=1-lp(t,tx-.2,tx)
        if k>0:
            y,x=np.nonzero(m);s=desl(m,8,8)&~m;b[s]=np.uint8(b[s]*(1-.0*k)+np.array((150,130,215))*.5*k*0+0) if False else np.uint8(np.clip(b[s]*(1+.7*k),0,255));b[m]=np.uint8(b[m]*(1-.8*k)+np.array((14,6,30))*.8*k);glow(b,x.mean(),y.mean(),220,(255,190,110),.8*max(0,1-(t-t0)/.35)*k);faisca(b,x.mean(),y.mean(),t-t0,14,i,(200,190,240),300)
    if ap>0:po(b,t-ta-.1,420,26,(140,125,190));po(b,t-ta-.1,1080,26,(140,125,190))
    q=t-ta # a luz varre a pedra lisa
    if 0<q<1.6:glow(b,1000-280*math.sin(q*2.2),380+480*q,330,(255,170,90),.5*math.sin(math.pi*q/1.6))
    rec=lp(t,tn-.1,tn+.35);b=respira(b,(0,650,560,1100),t,8,1.8);b=deform(b,(0,170,660,620),lambda ux,uy:(6*np.sin(t*1.9+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy)*((uy<.55)|(ux>.85)),0*ux))
    dx=7*math.sin(max(0,t-tt0)*2.2)*(t<tn)*(t>tt0) if t>tt0 else 0
    ds=lp(t,tx-.12,tx+.28)*(1-lp(t,ta+.3,ta+.75))
    # pupila vai da mao para a pedra
    ex=np.interp(t,[0,.8,1.0,tm-.1,tm,tf,tf+.1,ta,ta+.15,tn],[-12,-12,8,8,12,12,4,4,10,-2]);b=deform(b,(352,552,440,628),lambda ux,uy:(-ex*np.sin(np.pi*ux)*np.sin(np.pi*uy),0*ux));palp(b,395,582,51,51,pc(t,(.6,1.35,3.3,5.2)))
    b=deform(b,(360,740,500,820),lambda ux,uy:(0*ux,-7*rec*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
    b=camada(b,CT('braco11')[0],dx*(1-ds)-46*rec-30*ds,8*math.sin(max(0,t-tt0)*1.6)*(t<tn)-6+30*rec+120*ds,1,600,1000,1.2*math.sin(t*1.5)-7*rec-17*ds)
    sw=2.2*math.sin(t*2.6)+2.4*math.sin(t*9)*rec*max(0,1-(t-tn));b=camada(b,CT('lant11')[0],0,0,1,400,900,sw);glow(b,365,1300,520,(255,150,60),.36*fl(t));glow(b,365,1300,180,(255,225,160),.3*fl(t,3));glow(b,880,640,420,(255,140,60),.14*fl(t,1));puf(b,520,790,t,2.0,.3,.7,-.3,64)
    neve(b,t,26,150,-30);u=lp(t,tt0-.1,tt0+.5);v=lp(t,tn-.15,tn+.3)
    return cam(b,420+330*u-330*v,620+60*u-40*v,1.62-.08*t*(t<tt0)-.34*u+.62*v+.03*max(0,t-tn))
def desl(m,dx,dy):return cv2.warpAffine(m.astype(np.uint8),np.float32([[1,0,dx],[0,1,dy]]),(W,H))>0
# ---- 12. A briga em cima do muro
def c12(t):
    f=limpa('12',12,['iria12','noro12']);a=A3(12);b=f.copy()
    if 'n12' not in S:p=a.astype(int);sn=np.zeros((H,W),bool);sn[1178:]=True;S['n12']=sn;g=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY),(0,0),2);j=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,np.ones((41,41),np.uint8))>np.interp(np.arange(H),[1240,1360,1500],[17,14,8])[:,None];j[:1238]=False;j[1530:]=False;j=cv2.morphologyEx(j.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8));Y,X=np.mgrid[0:H,0:W];S['j12']=(j>0,np.hypot(X-540,(Y-1240)*1.2))
    ta,tj,tn,tk,tg=w(12,'Aldrava'),w(12,'Norvão'),w(12,'Norvão',1),w(12,'Aldrava',1),w(12,'ninguém');c1_=w(12,'jurava'),w(12,'jurava',1)
    b=deform(b,(0,0,1080,420),lambda ux,uy:(12*np.sin(t*.6+uy*6)*np.sin(np.pi*uy)*np.clip((np.hypot(ux*1080-675,uy*420-110)-90)/70,0,1),0*ux))
    susto=lp(t,tg-.05,tg+.12)
    def cR(b,c,dx,dy,px_,py_,rot):
        M=cv2.getRotationMatrix2D((px_,py_),rot,1);M[:,2]+=(dx,dy);l=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=cv2.merge([l[...,3]]*3);return cv2.add(cv2.multiply(l[...,:3],m,scale=1/255),cv2.multiply(b,255-m,scale=1/255))
    def pes(nm,box,cap,s,ts,at):
        c=CT(nm)[0];c=deform(c,cap,lambda ux,uy:(15*np.sin(t*5+uy*5+s)*np.sin(np.pi*uy)*np.sin(np.pi*ux),0*ux));c=respira(c,box,t,6,2.6,s)
        if at:bx=(300,430,380,510) if s==0 else (725,425,800,495);c=deform(c,bx,lambda ux,uy:(0*ux,-9*abs(math.sin(t*14))*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
        return c,sum(math.sin(math.pi*min(1,max(0,(t-q)/.28))) for q in ts)
    ci,pi_=pes('iria12',(100,480,420,760),(330,600,500,1010),0,(c1_[0],tj),t<tn-.1);cn,pn=pes('noro12',(720,460,1060,900),(545,620,740,1080),1,(c1_[1],tk),tn-.1<t<tg);tr=2*math.sin(t*44)*susto
    b=cR(b,ci,26*pi_-34*susto+tr,-6*pi_,200,1185,-1.8*pi_+4*susto);b=cR(b,cn,-26*pn+34*susto-tr,-6*pn,860,1185,1.8*pn-4*susto)
    b[S['n12']]=f[S['n12']];b[1178:1235]=a[1178:1235]
    if t>tg-.05: # as juntas do muro acendem sozinhas
        j,d=S['j12'];q=t-tg+.05;m=j&(d<1500*q);k=.75+.25*math.sin(t*6);b[m]=np.uint8(np.array((190,110,255))*k);n=cv2.resize(m[1200:1600].astype(np.uint8)*255,(W//8,50),interpolation=cv2.INTER_AREA);n=cv2.resize(cv2.GaussianBlur(n,(0,0),4),(W,400));b[1200:1600]=cv2.add(b[1200:1600],cv2.merge([cv2.convertScaleAbs(n,alpha=v*k) for v in (.75,.35,1.2)]));glow(b,540,1230,560,(140,70,255),.45*lp(q,0,.5)*k);po(b,q,1240,50,(170,160,220))
        for i in range(24):
            R=random.Random(i);u=(t*R.uniform(.3,.6)+R.random())%1;px(b,R.uniform(0,W)//6*6,(1240-700*u)//6*6,R.choice([6,10]),(int(200*(1-u)+40),int(120*(1-u)+30),255))
    neve(b,t,70,240,-120);jj=sac(t-tg,24,.7)+3*math.sin(t*50)*susto*(1-lp(t,tg+.7,tg+1.6))
    if t<tn-.08:return cam(b,270+30*pi_,520,1.85+.05*t,sac(t-c1_[0],8,.2))
    if t<tg-.12:return cam(b,856-22*pn,500,1.85+.05*(t-tn),sac(t-c1_[1],8,.2))
    return cam(b,540,860+130*lp(t,tg,DU[12]),1.22-.14*lp(t,tg,DU[12]),jj,jj*.7)
# ---- 13. De onde ele veio?
def c13(t):
    if 'f13' not in S:
        a=A3(13);f=a.copy();m=cv2.dilate(CT('bento13')[1],np.ones((21,21),np.uint8));q=cv2.resize(cv2.inpaint(cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA),cv2.resize(m,(W//4,H//4),interpolation=0),4,cv2.INPAINT_NS),(W,H),interpolation=0);m=cv2.GaussianBlur(m,(0,0),4)[...,None]/255.;f=(a*(1-m)+q*m).astype(np.uint8);S['f13']=f
    f=S['f13'];b=f.copy();tv,tc=w(13,'veio'),w(13,'Comenta')
    b=deform(b,(0,0,1080,1100),lambda ux,uy:(20*np.sin(t*.7+uy*9)*np.clip(((850-ux*1080)*1.41-uy*1100-40)/140,0,1)*np.clip((np.hypot(ux*1080-175,uy*1100-150)-80)/60,0,1)*np.clip(ux*12,0,1),0*ux))
    if 'j13' not in S:
        g=cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_RGB2GRAY),(0,0),1.2);Y,X=np.mgrid[0:H,0:W];j=(g<31)&(cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,np.ones((41,41),np.uint8))>11)&((850-X)*1.41<Y-30)&(Y<1395-.05*X)&(X>180);j=cv2.morphologyEx(j.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0;S['j13']=(j,np.hypot(X-220,Y-1380)+np.random.default_rng(2).random((H,W))*60)
    j,d=S['j13'];q=t-tv+.1
    if q>0:
        m=j&(d<1300*q);k=(.8+.2*math.sin(t*4))*(1-.35*lp(t,tc,tc+1));b[m]=np.uint8(np.array((170,100,255))*k);n=cv2.resize(cv2.GaussianBlur(cv2.resize(m.astype(np.uint8)*255,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),3),(W,H));b=cv2.add(b,cv2.merge([cv2.convertScaleAbs(n,alpha=v*k) for v in (.5,.22,.85)]))
    if tv+.02<t<tv+.10 or tv+.18<t<tv+.24:b=cv2.add(b,np.full_like(b,46))
    an=1-lp(t,1.0,1.35);ph=t*8.5;c=CT('bento13')[0];x=-62*max(0,1-t/1.3);b=camada(b,c,x,-7*abs(math.sin(ph))*an+1.2*math.sin(t*2.2),1,160,1440,(2.4*math.sin(ph))*an+2.5*lp(t,1.4,1.8));k=fl(t);glow(b,222+x,1385,230,(255,150,60),.55*k);glow(b,222+x,1385,60,(255,230,160),.5*k)
    puf(b,205+x,1300,t,1.8,.2,.4,-.9,16);neve(b,t,90,230,-90);e=ez((t-1.0)/(tc-1.0+.5));b=cam(b,210+330*e,1330-450*e,2.7-1.60*e-.014*max(0,t-tc));b=ideia(b,t,tc)
    r=DU[13]-t;return esc(b,max(0,r/.45)) if r<.45 else b
CE={1:c1,2:c2,3:c3,4:c4,5:c5,6:c6,7:c7,8:c8,9:c9,10:c10,11:c11,12:c12,13:c13}
def quadro(k,t):
    fr=np.ascontiguousarray(CE[k](t)).copy()
    if k==7 and t<.25:fr=esc(fr,t/.25)
    if k in(9,11) and DU[k]-t<.25:fr=esc(fr,max(0,(DU[k]-t)/.25))
    if k==10 and t<.25:fr=esc(fr,t/.25)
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
