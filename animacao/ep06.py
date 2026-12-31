"""Aldranor, episodio 6: Tres batidas. Animado cena por cena pelo Claude."""
import sys;_arg=sys.argv[:];sys.argv=['x']
from ferr import *
sys.argv=_arg;EP='/home/claude/ep6m/';usa(EP,'/home/claude/aldranor/entrada/ep06/')
R_=json.load(open('/home/claude/aldranor/episodios/ep06/roteiro.json'))['cenas'];FA_={i:c['fala'] for i,c in enumerate(R_,1)}
TP=json.load(open(EP+'voz/tempos.json'))
PRE={1:.4,2:.4,3:.35,4:.4,5:.4,6:.4,7:.35,8:.35,9:.6,10:.5,11:.4,12:.45,13:.4};POS={1:1.0,2:1.0,3:1.0,4:1.0,5:1.1,6:1.0,7:1.1,8:1.3,9:1.7,10:1.4,11:1.2,12:2.4,13:2.0}
WT={k:[PRE[k]+x for x in VZ.casa(FA_[k],TP[str(k)]['w'])] for k in FA_};DU={k:round((PRE[k]+TP[str(k)]['d']+POS[k])*30)/30 for k in FA_}
def w(k,p,n=0):
    l=[i for i,x in enumerate(FA_[k].split()) if VZ.limpo(x)==VZ.limpo(p)];return WT[k][l[n]]
CAP={}
for k,f in FA_.items():
    q=VZ.quebra(f);CAP[k]=[(WT[k][a],WT[k][q[j+1][0]] if j+1<len(q) else PRE[k]+TP[str(k)]['d']+.3,tx) for j,(a,tx) in enumerate(q)]
O2,A2,Y2,X2=(255,176,72),(128,186,255),(255,220,120),(214,150,255)
CORES={**{x:A2 for x in('Tito','Noro','Silêncio')},**{x:X2 for x in('bate','trono','três','Batia','rachadura','batidas','voz','pai','sumiu')},**{x:Y2 for x in('responder','prato','pão','rato','hora','lugar','arco','vela','escutar','bicho','raiva','nenhum','porta','mão','medo','Uma','Duas','Três','respirar','gente','palavra','palpite','melhores')}}
def oito(x,y,r):return [(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,2*math.pi,13)[:-1]]
P1_=((225,1320,46),(313,1205,33),(867,1360,48),(858,1162,23),(724,1231,21))
P10=((218,842,31),(546,883,28),(150,1098,33),(228,1205,24),(107,1260,25),(193,1324,31),(828,1347,35))
POL={
'noro2':(2,[[(705,640),(730,580),(760,530),(800,500),(940,500),(1050,560),(1065,640),(1050,770),(1000,800),(985,780),(960,815),(900,860),(850,810),(810,790),(790,770),(760,770),(720,700)]]),
'prato3':(3,[[(222,1130),(240,1090),(300,1062),(400,1062),(470,1090),(488,1130),(470,1170),(430,1200),(360,1215),(280,1200),(235,1170)]]),
'tito4':(4,[[(440,500),(470,430),(560,420),(640,470),(640,520),(620,560),(605,625),(635,580),(700,590),(712,660),(745,720),(740,790),(720,810),(715,900),(690,1010),(640,1060),(640,1150),(600,1200),(605,1290),(560,1290),(560,1355),(470,1355),(480,1200),(450,1170),(360,1130),(340,1060),(300,1070),(270,1140),(225,1100),(230,1040),(300,1000),(215,1020),(195,980),(210,920),(320,850),(340,760),(370,680),(400,610),(450,590),(440,540)]]),
'arg4':(4,[[(746,650),(760,622),(780,614),(800,622),(817,650),(815,680),(795,702),(765,702),(748,684)]]),
'tito7':(7,[[(425,850),(440,790),(480,740),(540,720),(620,740),(665,790),(740,770),(830,800),(890,850),(890,900),(950,960),(1000,1060),(1030,1150),(1079,1170),(1079,1310),(1030,1310),(1000,1320),(860,1340),(700,1345),(580,1310),(560,1285),(505,1285),(540,1200),(500,1080),(510,1000),(530,950),(500,910),(450,910)]]),
'mao7':(7,[[(470,1125),(480,1092),(590,1110),(580,1165),(545,1170),(500,1265),(507,1312),(480,1316),(400,1325),(330,1303),(340,1275),(440,1255),(472,1190)]]),
'punho8':(8,[[(250,900),(285,830),(285,770),(400,710),(460,660),(590,665),(700,470),(650,420),(640,350),(700,290),(695,220),(790,140),(775,60),(800,0),(1079,0),(1079,575),(980,580),(760,880),(750,960),(690,1040),(600,1100),(500,1160),(370,1140),(330,1100),(285,1020)]]),
'tito10':(10,[[(790,760),(800,700),(870,685),(960,710),(990,800),(970,870),(1079,820),(1079,1195),(1030,1215),(970,1220),(1000,1250),(1055,1290),(990,1312),(890,1300),(910,1240),(830,1190),(880,1270),(860,1290),(720,1300),(600,1300),(495,1270),(500,1210),(640,1110),(650,1040),(700,990),(730,900),(800,880),(810,850),(790,800)]]),
'cab11':(11,[[(0,720),(30,700),(70,660),(150,630),(280,630),(340,670),(430,710),(455,780),(495,800),(505,900),(500,1000),(430,1045),(320,1050),(200,1048),(60,1048),(0,1000)]]),
}
for i,p in enumerate(P1_):POL[f'p1{i}']=(1,[oito(*p)])
for i,p in enumerate(P10):POL[f'p10{i}']=(10,[oito(*p)])
def CT(n):
    r=corta(n,*POL[n])
    if not r[1].any(): # pedra pequena demais para o recorte automatico
        m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(POL[n][1][0])],255);m=cv2.erode(m,np.ones((5,5),np.uint8));r=S[('ct',n)]=(np.dstack([A3(POL[n][0]),m]),m)
    return r
def FU(nm,n,qs,poly=(),esp=9):
    def m():
        l=[CT(q)[1] for q in qs]
        for p in poly:z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[np.int32(p)],255);l.append(z)
        return l
    return limpo_(nm,n,m() if ('lp',nm) not in S else [],esp)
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
def rato(q=0,corre=0,cheira=0):
    "ratinho de perfil, virado para a esquerda; 48x26"
    c=np.zeros((28,52,3),np.uint8);m=np.zeros((28,52),np.uint8)
    def el(x,y,a,b_,k,g=0):cv2.ellipse(c,(int(x),int(y)),(a,b_),g,0,360,k,-1);cv2.ellipse(m,(int(x),int(y)),(a,b_),g,0,360,1,-1)
    dy=int(round(abs(math.sin(q))*2*corre));hx=int(round(cheira))
    p=np.int32([(34,19),(40,21),(44,18+int(2*math.sin(q))),(49,19-int(2*math.sin(q)))]);cv2.polylines(c,[p],False,(220,130,150),1);cv2.polylines(m,[p],False,1,1)
    el(27,17-dy,9,6,(112,92,124));el(31,17-dy,6,6,(98,78,112));el(16+hx,17-dy,6,4,(128,106,138));el(12+hx,18-dy,3,2,(140,118,148));el(19+hx,12-dy,3,3,(150,120,140));el(19+hx,12-dy,1,1,(230,150,170))
    for i,x in enumerate((19,24,30,34)):
        d=int(round(3*math.sin(q+i*1.6)*corre));cv2.line(c,(x,22-dy),(x+d,24),(220,140,155),1);cv2.line(m,(x,22-dy),(x+d,24),1,1)
    c[16-dy,14+hx]=(20,10,24);c[18-dy,9+hx]=(240,130,150);m[18-dy,9+hx]=1;return contorno(c,m)
def poe(b,s,x,y,z,k=1.):s=cv2.resize(s,None,fx=z,fy=z,interpolation=0);cola(b,s,x-s.shape[1]/2,y-s.shape[0]/2,k)
def lobo(t):
    "lobo uivando para a lua"
    c=np.full((62,62,3),(26,20,74),np.uint8);cv2.circle(c,(47,22),11,(196,214,255),-1);cv2.circle(c,(50,18),3,(166,186,240),-1);cv2.circle(c,(46,27),2,(166,186,240),-1);d=int(round(math.sin(t*5)*.6))
    q=np.zeros((62,62),np.uint8)
    corpo=[(8,62),(9,50),(13,41),(19,34),(23,28),(24,22),(22,17),(26,19),(29,17),(34,11+d),(40,5+d),(42,7+d),(38,13+d),(41,12+d),(42,14+d),(36,20),(35,27),(37,34),(37,48),(41,60),(41,62)]
    cv2.fillPoly(q,[np.int32(corpo)],1);cv2.fillPoly(q,[np.int32([(9,60),(3,52),(2,44),(5,50),(12,54)])],1);o=cv2.dilate(q,np.ones((3,3),np.uint8));c[o>0]=(120,140,235);c[q>0]=(24,14,46);c[57:]=(14,8,34);c[15+d,31]=(255,220,120)
    return cv2.resize(c,(248,248),interpolation=0)
def balao(b,x,y,im,t,t0,t1,cor,lado):
    if not t0<t<t1:return
    q=t-t0;z=(1.14 if q<.07 else 1)*(1-lp(t,t1-.1,t1));l=int(160*z);y=int(y+5*math.sin(t*4))
    if l<20:return
    for d,c in ((13,(16,8,28)),(7,cor)):
        cv2.rectangle(b,(x-l-d+14,y-l-d),(x+l+d-14,y+l+d),c,-1);cv2.rectangle(b,(x-l-d,y-l-d+14),(x+l+d,y+l+d-14),c,-1)
        for i in range(3):
            if lado:cv2.rectangle(b,(x+lado*(50+i*16)-20+i*4-d//2,y+l+i*15-2),(x+lado*(50+i*16)+20-i*4+d//2,y+l+i*15+15+d//2),c,-1)
    m=2*l-14;b[y-m//2:y-m//2+m,x-m//2:x-m//2+m]=cv2.resize(im,(m,m),interpolation=0)
# ---- 1. Alguma coisa bate
def f1():return FU('1',1,[f'p1{i}' for i in range(5)])
def c1(t):
    tb,tt_,th,tr=w(1,'bate'),w(1,'trono'),w(1,'Hoje'),w(1,'responder');K=(tb,tb+.34,tb+.68);b=f1().copy();h=bate(t,K,.40);esp=lp(t,th-.1,th+.25)*(1-lp(t,tr-.03,tr+.06));ex=lp(t,tr-.03,tr+.08)
    janneve(b,1,t,(410,30,672,420));b=pano2(b,248,165,346,392,t,7);b=pano2(b,740,165,838,392,t,7,1.6)
    base=-.42+.06*math.sin(t*3);b=esc(b,.72+.20*min(1.2,h)-.30*esp+.30*ex);pulsa(b,1,base+1.05*h-.40*esp+1.0*ex*(.8+.2*math.sin(t*11)),(0,880,1080,1600));raios(b,t,.22*h+.45*ex,540,960,940);glow(b,540,1180,520,(170,60,255),.10+.32*h+.30*ex)
    def alt(i):
        r=[1,.8,1.1,.6,.55][i];y=0;ro=0
        for k in K:
            u=(t-k-.02*i)/.32
            if 0<u<1:y-=150*r*4*u*(1-u)*.8;ro+=40*math.sin(u*math.pi)*(-1)**i
        return y-ex*(90+60*r+10*math.sin(t*3+i))*lp(t,tr,tr+.5),ro+ex*18*math.sin(t*2+i)
    b=pedrinhas(b,'p1',P1_,alt)
    for k in K:onda(b,540,1330,t-k,560,.26,(226,160,255),54,14);po(b,t-k,1290,22,(150,110,210))
    if ex:po(b,t-tr,1290,40,(190,140,250));onda(b,540,1330,t-tr,760,.28,(240,190,255),70,18,1.0)
    subir(b,540,1300,150,t,34,700,k=.35+.65*ex);poeira(b,t,30);s=sum(sac(t-k,16,.3) for k in K)+sac(t-tr,24,.5)
    if t<tb+.95:e=lp(t,0,tb);return cam(b,540,1210,1.95-.12*e-.05*trem(t,K,6),0,s)
    if t<th-.1:e=ez((t-tb-.95)/.5);return cam(b,540,1210-640*e,1.83-.28*e+.05*(t-tt_),0,s)
    e=ez((t-tr+.05)/.3);q=lp(t,th-.1,tr);return cam(b,540,800+60*q,1.32-.16*q-.12*e,0,s)
# ---- 2. Tito conta, Noro ri
def f2():return FU('2',2,['noro2'])
def prato2(t):
    if 'pr2' not in S:S['pr2']=cv2.resize(A3(3)[985:1295,200:510],(246,246),interpolation=cv2.INTER_AREA)
    return S['pr2']
def rato2(t):
    o=np.full((246,246,3),(58,40,92),np.uint8);o[176:]=(38,24,66);cv2.circle(o,(123,118),96,(82,58,124),-1);o[176:]=(38,24,66);s=rato(t*9,.4,round(.5+.5*math.sin(t*14)));poe(o,s,124,146,4);return o
def c2(t):
    tc,tn,tp,tpa,tq,tN,tr,ts=w(2,'contou'),w(2,'Noro'),w(2,'prato'),w(2,'pão'),w(2,'quente'),w(2,'Noro',1),w(2,'risada'),w(2,'rato');fim=PRE[2]+TP['2']['d'];b=f2().copy();src=b.copy()
    b=fogo(b,(400,540,668,770),t,15);glow(b,530,720,430,(255,120,30),.34*fl(t));janneve(b,2,t,(815,30,1055,510));glow(b,980,130,190,(90,140,255),.25)
    # Tito fala, mexe a mao, oferece o pao
    vt=fala(t,w(2,'Tito'),tN-.35);b=fecha(b,(318,775,385,850),26*(1-vt)-6);palp(b,325,730,24,22,pc(t,(.55,tp+.3,tN+.15)),(246,150,106));b=vento(b,(60,500,430,800),t,7,0,2.0);g=lp(t,tc,tc+.3)*(1-lp(t,tN-.2,tN))
    b=deform(b,(80,940,430,1290),lambda ux,uy:(6*g*math.sin(t*5)*jan(ux,uy),-14*g*math.sin(t*5)*jan(ux,uy)));of=lp(t,tpa-.1,tpa+.2)*(1-lp(t,tN,tN+.3));b=deform(b,(375,835,645,1130),lambda ux,uy:(0*ux,(16*of+3*math.sin(t*2.4))*jan(ux,uy)));b=respira(b,(0,830,400,1300),t,5,2.0)
    fumaca(b,505,868-14*of,t,.5+.7*of,230,3)
    glow(b,505,930,230,(255,190,100),.30*of)
    # Noro gargalha: cabeca vai para tras, ombros sobem
    ri=lp(t,tN+.1,tr)*(1-.55*lp(t,fim+.3,fim+.8));j=abs(math.sin(t*15))*ri;b=deform(b,(640,790,1079,1250),lambda ux,uy:(0*ux,-13*j*jan(ux,uy)))
    n=CT('noro2')[0];n=fecha(n,(800,680,905,755),34*(1-ri)+ -14*j);palp(n,872,640,26,16,0 if ri<.5 else pc(t,(ts+.1,)),(240,150,110));b=camada(b,n,0,-9*j,1,930,820,-4.5*ri+2.2*j)
    if ri>.3:
        for i in range(6):
            q=(t-tN-.2-.24*i)/1.1
            if 0<q<1:gg=tt('HA','px700',(18,22,26)[i%3],(255,232,190),2,4);cola(b,gg,(690-150*q+(i%2)*70)-gg.shape[1]/2,560-330*q-40*(i%3),min(1,(1-q)*3))
    neve(b,t,0) if False else None;R=random.Random(2)
    for i in range(20):u=(t*.45+i/20)%1;px(b,(530+R.uniform(-120,120)+30*math.sin(i+t*2)*u)//6*6,(740-520*u)//6*6,R.choice([6,8]),(255,int(200-90*u),60))
    if t<tp-.16:
        e=lp(t,0,tn);b=cam(b,300+150*lp(t,tn-.1,tn+.3),770,1.75-.05*e-.35*lp(t,tn-.1,tn+.3));a=1-lp(t,tn-.12,tn+.05);cen(b,tt('EPISÓDIO','px700',34,CL,3),540,210,a);cen(b,tt('6','ps',56,Y2,3),540,345-(20 if t<.12 else 0),a);return b
    if t<tpa-.18:b=cam(b,330,790,1.62+.04*(t-tp));balao(b,800,470,prato2(t),t,tp-.1,tpa-.18,(255,176,72),-1);return b
    if t<tN-.12:return cam(b,440,870,1.95+.10*(t-tpa))
    q=t-tN+.12;b=cam(b,820,760,1.62+.05*q,0,5*math.sin(t*30)*ri*(t<ts));balao(b,250,490,rato2(t),t,ts-.12,DU[2]+1,(150,120,200),1);return b
# ---- 3. Rato nao bate tres vezes
AN3=((540,945,165,76),(540,945,312,142),(540,945,455,238))
def f3():
    if 'f3' not in S:
        f=FU('3',3,['prato3']);s=cv2.resize(cv2.GaussianBlur(cv2.medianBlur(cv2.resize(f,(W//6,H//6),interpolation=cv2.INTER_AREA),39),(0,0),3),(W,H),interpolation=cv2.INTER_LINEAR);d=[]
        g=cv2.cvtColor(f,cv2.COLOR_RGB2GRAY).astype(int)-cv2.cvtColor(s,cv2.COLOR_RGB2GRAY).astype(int);cr=np.zeros((H,W),np.uint8);cv2.polylines(cr,[np.int32([(370,630),(385,690),(425,730),(440,790),(480,810),(510,850),(505,880),(525,905),(510,935),(560,965),(585,985),(585,1010),(600,1030),(595,1060),(650,1100),(655,1130),(705,1165),(745,1195),(765,1245),(820,1275),(850,1310),(900,1345)])],False,1,44)
        for cx,cy,rx,ry in AN3:
            e=np.abs(np.hypot((XX-cx)/rx,(YY-cy)/ry)-1);d.append(np.clip(1.5-e/(34./rx+.05),0,1)*(cr==0)*(YY>690)*(XX<985))
        no=np.float32(np.random.default_rng(5).normal(0,1,(H//6,W//6)));no=cv2.resize(no,(W,H),interpolation=0)[...,None];S['f3']=f;S['s3']=np.clip(s*(1+.10*no),0,255).astype(np.float32);S['d3']=[cv2.GaussianBlur(x.astype(np.float32),(0,0),5)[...,None] for x in d]
    return S['f3']
def c3(t):
    tr,tn,tt_,tv,ts1,th,ts2,tl=w(3,'rato'),w(3,'não'),w(3,'três'),w(3,'vezes'),w(3,'Sempre'),w(3,'hora'),w(3,'Sempre',1),w(3,'lugar');K=(tt_,tt_+.30,tt_+.60);K2=(th,);K3=(tl,);T=K+K2+K3;f3();b=S['f3'].astype(np.float32)
    for i,m in enumerate(S['d3']):
        a=lp(t,K[i],K[i]+.12)*(1-.45*lp(t,K[i]+.4,K[i]+1.6))+.35*bate(t,K2+K3,.6);a=min(1.25,a);b=b*(1-m*(1-min(1,a)))+S['s3']*m*(1-min(1,a));b+=m*max(0,a-.8)*np.float32((70,30,90))
    b=np.clip(b,0,255).astype(np.uint8);h=bate(t,T,.42);pulsa(b,3,-.40+.95*h,(300,600,960,1400));janneve(b,3,t,(195,15,395,330));b=pano2(b,75,200,145,378,t,6);b=pano2(b,462,135,522,304,t,6,1.3)
    lu=.5+.5*math.sin(t*1.1);glow(b,843,562,300,(60,120,255),.14+.10*lu+.35*lp(t,ts1,th)*(1-lp(t,ts2-.1,ts2+.1)))
    # o prato pula
    tr_=min(1.4,trem(t,T,6));som_chao(b,355,1195,150,24,.35);b=camada(b,CT('prato3')[0],2*math.sin(t*40)*tr_,-30*tr_*abs(math.sin(t*18)),1,355,1140,4*math.sin(t*31)*tr_)
    # o ratinho cheira o prato e foge na primeira batida
    q=t-tt_-.02
    if q<.9:
        if q<0:x=560+40*(1-lp(t,0,.45));y=1172;s=rato(t*14,1-lp(t,.35,.5),round(.6*math.sin(t*16)-.4));poe(b,s,x,y,6)
        else:x=560+60*q+1000*max(0,q-.10)**1.3;y=1172-90*math.sin(min(1,q/.25)*math.pi)+70*q;poe(b,rato(t*30,1,0)[:,::-1],x,y,6)
    for k in T:onda(b,540,945,t-k,500,.50,(226,160,255),50,10,.9);po(b,t-k,1180,16,(150,110,210))
    subir(b,520,960,110,t,24,300,k=.7);poeira(b,t,30);s=sum(sac(t-k,13,.3) for k in T)
    if t<tt_-.06:return cam(b,470,1120,2.0+.10*t,0,s)
    if t<ts1-.12:e=ez((t-tt_+.06)/.4);return cam(b,480+50*e,1100-190*e,2.0-.80*e,0,s)
    if t<ts2-.12:q=t-ts1+.12;return cam(b,760+40*ez(q/.8),620,1.75+.07*q,0,s)
    q=t-ts2+.12;e=ez(q/.8);return cam(b,400+90*e,640+330*e,1.75+.10*q,0,s)
# ---- 4. So uma vela
def f4():
    if 'f4' not in S:
        f=FU('4',4,['tito4']).copy();a=A3(4);m=larga('tito4',25);ed=np.interp(np.arange(H),[80,400,1100,1300],[566,572,640,640])[:,None];le=np.interp(np.arange(H),[90,400,800,1290],[392,362,350,338])[:,None]
        pr=(m|(larga('tito4',47)&(XX>690)&(XX<752)))&(XX>=ed)&(YY<1288);f=grao(pr,a[np.where((YY>560)&(YY<740),440+tri(YY-560,90),YY),746+tri(XX-746,68)],f);ce=m&(XX<ed)&(XX>le)&(YY<1230);g=np.zeros_like(f);g[:]=(8,14,78);R=random.Random(6);g=(g*(1+.12*cv2.resize(np.float32(np.random.default_rng(2).normal(0,1,(H//6,W//6))),(W,H),interpolation=0)[...,None])).clip(0,255).astype(np.uint8)
        for i in range(70):x,y=R.randrange(340,640)//5*5,R.randrange(380,1200)//5*5;q=R.choice([5,8,10]);g[y:y+q,x:x+q]=R.choice([(150,180,255),(210,224,255),(70,96,210)])
        f=grao(ce,g,f);es=m&(XX<=le)&(YY<1288);f=grao(es,a[np.where(YY>780,715+tri(YY-780,62),YY),XX],f)
        nv=m&(YY>=1200)&(YY<1300)&(XX<ed)&(XX>le);f=grao(nv,a[YY,352+tri(XX-352,95)],f);ch=m&(YY>=1300);f=grao(ch,a[YY,np.minimum(XX+130,W-1)],f)
        S['f4']=f
    return S['f4']
def anda4(t,ph,k):
    c=CT('tito4')[0];s=math.sin(ph)*k
    c=deform(c,(430,960,585,1370),lambda ux,uy:(-13*s*uy*np.sin(np.pi*np.clip(ux,.02,.98)),24*max(0,s)*uy*np.clip((1-uy)*14,0,1)));c=deform(c,(555,980,650,1300),lambda ux,uy:(11*s*uy*np.sin(np.pi*np.clip(ux,.02,.98)),20*max(0,-s)*uy*np.clip((1-uy)*14,0,1)))
    c=deform(c,(190,820,480,1180),lambda ux,uy:(9*np.sin(t*5-ux*5)*(1-ux)*np.clip(ux*8,0,1),18*np.sin(t*5.2-ux*6)*(1-ux)*np.clip(ux*8,0,1)*np.sin(np.pi*np.clip(uy,.04,.96))));c=vento(c,(435,415,650,570),t,6,0,3)
    return c
def arco4(t):
    if 'ar4' not in S:S['ar4']=cv2.resize(A3(2)[30:510,0:320][:, :],(246,369),interpolation=cv2.INTER_AREA)[60:306]
    return S['ar4']
def c4(t):
    tt_,tn,ta,tl,tv,tf,te=w(4,'Tito'),w(4,'não'),w(4,'arco'),w(4,'Levou',1),w(4,'vela'),w(4,'foi'),w(4,'escutar');b=f4().copy();b=pano2(b,48,330,166,690,t,8);b=pano2(b,930,330,1048,690,t,8,1.5)
    glow(b,525,208,240,(80,140,255),.35);ven=lp(t,0,.3)
    R=random.Random(4) # neve entra pela porta
    for i in range(70):
        u=(t*R.uniform(.35,.7)+i/70)%1;x0,y0=R.uniform(370,560),R.uniform(100,1000);X=x0-260*u*R.uniform(.4,1.2)+10*math.sin(i+t*3);Y=y0+430*u;s=R.choice([6,8,12]);k=1-u*.5
        if Y<1330:px(b,X//4*4,Y//4*4,s,(int(196*k)+20,int(208*k)+20,255))
    an=1-lp(t,tt_+.25,tt_+.55)+lp(t,tf-.1,tf+.1);an=min(1,an);ph=t*7.5;z=.80+.20*lp(t,0,tt_+.5)+.16*lp(t,tf-.1,DU[4]);dy=-36*(1-lp(t,0,tt_+.5))+70*lp(t,tf-.1,DU[4])
    c=anda4(t,ph,an);fr=.4+.6*abs(math.sin(t*2.7));c=fogo(c,(588,598,650,690),t,6+4*fr,0,-7*fr);palp(c,567,554,15,13,pc(t,(tn+.1,te)),(236,140,100));palp(c,606,549,9,11,pc(t,(tn+.1,te)),(236,140,100))
    c=deform(c,(630,570,730,720),lambda ux,uy:(3*math.sin(t*3.1)*jan(ux,uy),0*ux));lz=.8+.2*fl(t);som_chao(b,540,1350+dy,200*z,22,.5);b=camada(b,c,0,dy-7*abs(math.sin(ph))*an,z,530,1350,1.0*math.sin(ph)*an)
    vx,vy=530+(617-530)*z,1350+(655-1350)*z+dy;glow(b,vx,vy,120,(255,220,130),.55*lz);glow(b,vx,vy+30,420,(255,140,50),.36*lz*fl(t,3));glow(b,560,1370,330,(255,130,50),.20*lz)
    if an>.2:po(b,(t*2.4)%1*.8,1375+dy,5,(170,160,220))
    if t<tn-.1:e=lp(t,0,tn-.1);return cam(b,520,760+40*e,1.02+.16*e)
    if t<tl+.12:
        q=t-tn+.1;b=cam(b,560,640,1.95+.05*q);im=arco4(t).copy();k=lp(t,ta+.02,ta+.13)
        balao(b,850,330,im,t,tn-.06,tl+.12,(128,186,255),-1)
        if k>0 and t<tl+.03: # risco vermelho: o arco ficou
            z=b.copy();l=int(118*k);y=int(330+5*math.sin(t*4))
            for e_,cc in ((38,(20,8,24)),(22,(255,84,70))):cv2.line(z,(850-118,y-118),(850-118+2*l,y-118+2*l),cc,e_)
            b=z
        return b
    if t<tf-.12:q=t-tl-.12;return cam(b,630,670,2.35+.25*q)
    e=ez((t-tf+.12)/.6);return cam(b,560,860,1.75-.45*e)
# ---- 5. Som de bicho, som de gente
def raiva5():
    if 'rv5' not in S:S['rv5']=cv2.resize(cv2.imread('/home/claude/aldranor/entrada/ep05/08.png')[330:1230,90:990,::-1],(246,246),interpolation=cv2.INTER_AREA)
    return S['rv5'].copy()
def ecos(b,x0,y0,x1,y1,t,c,n=5,amp=1.):
    "arcos de som que chegam no ouvido"
    a0=math.atan2(y0-y1,x0-x1);D=math.hypot(x0-x1,y0-y1)
    for i in range(n):
        u=(t*.9+i/n)%1;r=D*(1-u)+20;k=math.sin(math.pi*u)*amp
        if k<.15:continue
        for a in np.linspace(a0-.30,a0+.30,int(8+r/22)):px(b,(x1+r*math.cos(a))//5*5,(y1+r*math.sin(a))//5*5,int(6+4*k),tuple(int(v*k) for v in c))
def c5(t):
    ts1,tb,te,tg,tr,ta,tn,td=w(5,'som'),w(5,'bicho'),w(5,'E'),w(5,'gente'),w(5,'raiva'),w(5,'Aquilo'),w(5,'nenhum'),w(5,'dois');b=A3(5).copy();K=(ta+.05,tn,tn+.55);h=bate(t,K,.5)
    b=fogo(b,(-60+60,1060,60,1260),t,8);inc=2.2*math.sin(t*.9)+1.6*lp(t,tb-.2,tb)-3.2*lp(t,tg-.2,tg)+3.0*lp(t,ta-.1,ta+.2)
    r=math.radians(inc);b=deform(b,(0,0,1080,1260),lambda ux,uy:((-(uy*1260-1120)*r)*np.clip(jan(ux,uy)*2.2,0,1)*.8,((ux*1080-620)*r)*np.clip(jan(ux,uy)*2.2,0,1)*.8))
    b=vento(b,(0,30,1000,640),t,13,0,1.7);b=vento(b,(60,560,400,900),t,8,1,2.2);b=respira(b,(0,1000,1080,1560),t,12,1.8)
    # as sobrancelhas apertam quando ele reconhece o som; o canto da boca mexe
    ap=.5*bate(t,(tb,tr),.9)+lp(t,tn-.05,tn+.1);b=deform(b,(350,560,790,740),lambda ux,uy:(0*ux,(-9*ap+2*math.sin(t*2))*np.cos((ux-.5)*3.1)*jan(ux,uy)));b=deform(b,(590,840,800,950),lambda ux,uy:(0*ux,7*ap*jan(ux,uy)))
    glow(b,20,1170,520,(255,150,50),.30*fl(t));glow(b,310,850,150,(255,200,110),.20+.25*math.sin(t*5)**2*(t<ta));glow(b,650,1420,820,(170,60,255),.10+.42*h);glow(b,700,980,300,(200,90,255),.26*h)
    for k in K:po(b,t-k,1420,24,(190,130,250))
    poeira(b,t,30);s=sum(sac(t-k,8,.3) for k in K);
    if t<ta-.12:
        if t<ts1-.05:return cam(b,540,700,1.10+.06*t)
        e=ez((t-ts1+.05)/.4);z=1.15+.18*e;c=cam(b,540-70*e,740,z);sx,sy=(300-(540-70*e))*z+540,(850-740)*z+960;sx=max(sx,120)
        g=t>=te+.1;ecos(c,200,520,sx,sy,t,(255,140,110) if g else (160,190,255),5,1 if (tb-.3<t<te) or t>tg-.2 else .35)
        balao(c,215,360,lobo(t),t,tb-.12,te+.12,(128,186,255),1)
        if t>tg-.12:
            im=raiva5();im=cv2.resize(im[6:240,6:240],(246,246),interpolation=0) if int(t*12)%2 else im;balao(c,215,360,im,t,tg-.12,ta-.14,(255,120,90),1)
        return c
    q=t-ta+.12;ecos_=cam(b,560,770,1.42+.13*q+.03*h,0,s);
    return ecos_
# ---- 6. Como quem chama numa porta
def f6():
    if 'f6' not in S:
        f=FU('6',6,[],[[(345,655),(345,540),(390,505),(560,500),(560,430),(600,430),(690,490),(750,640),(748,690),(700,625),(640,612),(520,600),(420,650),(400,650),(392,625),(405,610),(395,605),(368,655)]],5).copy();cv2.polylines(f,[np.int32([(371,672),(372,650),(384,632),(396,618)])],False,(60,20,20),14);S['f6']=f
    return S['f6']
def chamag(b,x,y,h,l,t,sd=0,e=8,k=1.):
    "chama grande de vela em pixels; l e a inclinacao (0 em pe, 1 deitada para a direita)"
    q=int(t*15)/15;n=34;Hh,Ww=int(h*1.5/e)+8,int(h*3.6/e)+10;c=np.zeros((Hh,Ww,3),np.uint8);bx,by=Ww/2-l*h*.8/e,Hh-5;hh=h*(1+.07*math.sin(q*17+sd))*(.74+.26*min(1,l*1.6))/e;M=[]
    for i in range(n):
        u=i/(n-1);X=bx+l*hh*1.5*u**1.2+(2.6*math.sin(q*12+sd+u*4))*u*(1-abs(l)*.5);Y=by-hh*(math.sin(min(1,u*1.25)*math.pi/2)*(1-.42*abs(l))-abs(l)*.30*max(0,u-.55)*2-(1-abs(l))*0)-(1-abs(l))*hh*.25*u-abs(l)*1.2*math.sin(u*4-q*16);r=hh*(.155+.085*max(0,1-l*1.6))*(min(1,.60+u*1.9))*(1-u)**(.62+.25*max(0,1-l*1.6));M.append((X,Y,r))
    for g,cc,d,lim in ((1.,(255,132,0),1.1,1),(.98,(255,190,20),0,.86),(.55,(255,244,170),0,.60)):
        for i,(X,Y,r) in enumerate(M):
            if i<=n*lim:cv2.circle(c,(int(round(X)),int(round(Y))),max(0,int(round(r*g+d))),cc,-1)
    m=(c.max(2)>0).astype(np.uint8)*255;o=cv2.resize(np.dstack([c,m]),None,fx=e,fy=e,interpolation=0);glow(b,x+l*h*.6,y-h*.45,int(h*2.0),(255,150,50),.50*k*fl(t,sd));cola(b,o,x-bx*e,y-by*e)
def porta6(t,t0,K):
    "a porta que ninguem abre: a argola bate sozinha"
    if 'pt6' not in S:
        f=f4();f=preenche(f,CT('arg4')[1],5);k=larga('arg4',17)&(YY>628);S['pt6']=grao(k,A3(4)[np.clip(YY+92,0,H-1),XX],f)
    b=S['pt6'].copy();an=0
    for k in K:
        u=(t-k)/.22
        if -1.1<u<0:an=max(an,math.sin(max(0,1+u/1.1)*math.pi/2))
    sy=1-.42*an;M=np.float32([[1+.10*an,0,780*(-.10*an)],[0,sy,622*(1-sy)-4*an]]);som_chao(b,780+10*an,672+20*an,46,30,.55);l=cv2.warpAffine(CT('arg4')[0],M,(W,H),flags=0);m=cv2.merge([l[...,3]]*3);b=cv2.add(cv2.multiply(l[...,:3],m,scale=1/255),cv2.multiply(b,255-m,scale=1/255))
    h=bate(t,K,.4);b=cv2.transform(b,np.float32([[.80,.08,.12],[.06,.62,.10],[.12,.10,1.0]]));glow(b,780,690,260,(150,80,255),.25+.35*h)
    for k in K:onda(b,780,690,t-k,170,1.0,(214,150,255),26,6,.5);faisca(b,780,700,t-k,8,2,(220,180,255),180)
    return b,h
def c6(t):
    tb,td,tp,te,tc,tpo,tn=w(6,'Batia'),w(6,'devagar'),w(6,'Parava'),w(6,'esperava'),w(6,'chama'),w(6,'porta'),w(6,'abre');K=(tb+.02,tb+.68,tp-.30);cm=w(6,'Como')-.12
    if t>=cm:
        KK=(tc+.05,tpo-.02,tpo+.36);b,h=porta6(t,cm,KK);q=t-cm;poeira(b,t,24);s=sum(sac(t-k,8,.25) for k in KK);v=np.clip(1.25-np.hypot((XX[::4,::4]-540)/760.,(YY[::4,::4]-960)/1150.),.15,1);b=cam(b,800,680,2.6+.14*q-.45*lp(t,tn-.35,DU[6]),0,s);return (b*cv2.resize(v.astype(np.float32),(W,H))[...,None]).astype(np.uint8)
    b=f6().copy();h=bate(t,K,.62);esp=lp(t,tp-.02,tp+.22);b=esc(b,.86+.14*min(1,h));pulsa(b,6,-.30+1.1*h-.45*esp,(480,400,1080,1420));glow(b,770,900,330,(190,70,255),.10+.45*h)
    # a chama se deita para a rachadura a cada batida e fica em pe quando ela para
    l=.35+.62*min(1,h)-.33*esp+.05*math.sin(t*3);chamag(b,384,642,205-20*h,max(0,l),t);glow(b,420,1060,340,(255,130,40),.16*fl(t))
    R=random.Random(3) # poeira caindo dentro da rachadura
    for i in range(26):u=(t*R.uniform(.5,.9)+i/26)%1;px(b,(790+R.uniform(-50,60)*(1-u)+0)//6*6,(330+560*u*u+60*u)//6*6,R.choice([6,8,12]),(236,190,250))
    for k in K:onda(b,770,960,t-k,430,.42,(236,170,255),46,12,.9);po(b,t-k,1240,14,(170,110,210))
    poeira(b,t,20);s=sum(sac(t-k,12,.35) for k in K)
    if t<tp-.05:return cam(b,560,820,1.12+.05*t,0,s)
    e=ez((t-tp+.05)/.6);return cam(b,560+60*e,820+20*e,1.25+.22*e+.05*(t-tp),0,s)
# ---- 7. A mao na pedra
RC7=(150,860,440,1490)
def f7():
    if 'f7' not in S:
        f=FU('7',7,['tito7','mao7']).copy();a=A3(7);m=larga('tito7',25)|larga('mao7',21);c1_=m&(YY>1092)&(YY<1345);f=grao(c1_,a[1347+tri(YY-1347,84),XX],f);d=m&(YY>876)&(YY<=1092)&(XX<940);f=grao(d,a[YY,405+tri(XX-405,30)],f);S['f7']=f
    return S['f7']
def c7(t):
    ti,ta,tc,te,tm,tp,tE,tme,tv=w(7,'Tito'),w(7,'ajoelhou'),w(7,'chão'),w(7,'Encostou'),w(7,'mão'),w(7,'pedra'),w(7,'E'),w(7,'medo'),w(7,'verdade');toq=tm+.12;b=f7().copy();janneve(b,7,t,(415,35,665,590));b=pano2(b,248,165,340,385,t,7);b=pano2(b,740,165,832,392,t,7,1.6)
    h=bate(t,(toq,),.7);md=lp(t,tme-.1,tme+.2);pulsa(b,7,-.25+.10*math.sin(t*3)+.9*h+.30*md*abs(math.sin(t*4)),RC7);b=fogo(b,(130,1090,275,1202),t,8,0,-10*h);glow(b,195,1165,200,(255,150,50),.40*fl(t))
    # o corpo desce ate o chao
    u=lp(t,ta-.12,tc+.02);q=max(0,t-tc-.02);dy=-190*(1-u)+14*math.exp(-q*9)*math.sin(q*26)*(q>0);rot=7*(1-u);c=CT('tito7')[0].copy();c[...,3][larga('mao7',25)&(YY>1172)&(XX<565)]=0
    c=vento(c,(420,715,680,920),t,7,0,2.2);c=deform(c,(700,790,1079,1310),lambda ux,uy:(8*np.sin(t*2+uy*4)*jan(ux,uy),(6*np.sin(t*2.2+ux*4)-30*(1-u))*jan(ux,uy)));c=respira(c,(560,930,900,1300),t,7+6*md,2.0+3*md);tre=1.6*md*math.sin(t*47)
    palp(c,551,889,16,15,pc(t,(.5,tE,tv+.35)),(236,130,110));c=fecha(c,(545,920,595,965),10*md*abs(math.sin(t*23)))
    m=CT('mao7')[0];v=lp(t,te-.02,toq);ang=-46*(1-v)
    if 0<t-toq<.5:ang+=-3*math.exp(-(t-toq)*9)*math.sin((t-toq)*30)
    if tme<t:ang+=.5*math.sin(t*44)
    som_chao(b,800,1330,330*u+40,18,.5*u);som_chao(b,420,1312,90*v,12,.45*v);M=cv2.getRotationMatrix2D((535,1115),ang,1);m=cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR);b=camada(b,m,tre,dy,1,700,1300,rot);b=camada(b,c,tre,dy,1,700,1300,rot)
    po(b,t-tc,1345,26,(150,120,210));onda(b,420,1300,t-toq,520,.24,(236,170,255),60,13,1.0);glow(b,410,1295,190,(220,120,255),.7*h);lagrima(b,(588,872),(590,935),(t-tme-.1)/.9,7);lagrima(b,(588,872),(590,935),(t-tv-.4)/.9,7)
    subir(b,320,1250,60,t,22,420,k=.7);poeira(b,t,34);s=sac(t-tc,12,.3)+sac(t-toq,7,.25)
    if t<te-.12:e=lp(t,ta-.10,tc+.10);return cam(b,620-30*e,600+350*e-20*lp(t,0,ta)*(1-e),1.95-.75*e,0,s)
    if t<tE-.05:q=t-te+.12;return cam(b,430,1190,1.75+.10*q,0,s)
    q=t-tE+.05;return cam(b,575,900,2.45+.16*q,2.0*math.sin(t*41)*md,0)
# ---- 8. Uma, duas, tres
PE8=((870,848,16),(880,930,42),(812,898,12),(795,935,10),(825,975,12),(778,990,16),(940,1000,20),(825,1040,40),(898,1025,12),(928,1098,14),(848,1175,42),(376,646,24),(398,570,10),(428,605,11),(484,578,13),(463,625,8),(506,626,8),(328,690,10),(354,693,8),(736,1035,10))
def f8():
    if 'f8' not in S:
        a=A3(8);m=np.zeros((H,W),np.uint8);[cv2.circle(m,(x,y),q,255,-1) for x,y,q in PE8];a=preenche(a,m,3);f=preenche(a,np.maximum(CT('punho8')[1],0),9) if True else FU('8',8,['punho8'],[[(280,1080),(420,1140),(560,1140),(700,1060),(790,1040),(800,1110),(700,1180),(560,1205),(400,1205),(260,1190),(235,1100)]]).copy();m=larga('punho8',27);z=np.zeros((H,W),np.uint8);cv2.fillPoly(z,[np.int32([(240,1040),(800,1020),(800,1130),(700,1190),(400,1215),(230,1200)])],1);m|=z>0
        g=a[YY,960+tri(XX-960,115)];f=grao(m&(YY>=600),g,f);f=grao(m&(YY<600),a[YY,390+tri(XX-390,200)],f)
        l=np.clip(1-(np.hypot((XX-430)/520.,(YY-1180)/210.)),0,1)[...,None]*.55;f=np.clip(f*(1+l)+l*np.float32((70,20,80)),0,255).astype(np.uint8);S['f8']=f
    return S['f8']
def c8(t):
    tf,tm,tb,t1,t2,t3=w(8,'fechou'),w(8,'mão'),w(8,'bateu'),w(8,'Uma'),w(8,'Duas'),w(8,'Três');K=(t1+.04,t2+.04,t3+.04);b=f8().copy();h=bate(t,K,.5);n=sum(t>=k for k in K);fim=K[2]
    pulsa(b,8,-.20+.05*math.sin(t*4)+.75*h-.15*lp(t,fim+.6,DU[8]),(0,400,1080,1450));glow(b,430,1160,420,(220,110,255),.40*h)
    # altura do punho: sobe antes de cada palavra e cai na palavra
    y=-430*(1-lp(t,.05,tf+.2))-150
    P=[(0,-560),(tf+.15,-175),(tb+.25,-200),(K[0]-.13,-235),(K[0],0),(K[0]+.16,0),(K[1]-.13,-200),(K[1],0),(K[1]+.22,0),(K[2]-.24,-320),(K[2]-.12,-335),(K[2],0),(99,0)];y=float(np.interp(t,[p[0] for p in P],[p[1] for p in P]));ab=1-lp(t,tf+.05,tm+.15);c=CT('punho8')[0].copy();c[1154:,:,3]=0
    # os dedos se fecham: a mao comeca mais solta e aperta
    if ab>0:c=deform(c,(230,640,640,1180),lambda ux,uy:(34*ab*jan(ux,uy)*(uy-.3),-46*ab*jan(ux,uy)*(uy-.2)))
    ap=lp(t,tm,tm+.2)*(1-lp(t,tb,tb+.3));c=deform(c,(240,650,760,1170),lambda ux,uy:((ux-.5)*26*(ap+.8*h)*jan(ux,uy),(uy-.5)*(20*ap-34*h)*jan(ux,uy)))
    al=min(1,-y/330);som_chao(b,450,1150,250-70*al,46-14*al,.70-.35*al);tq=1.8*math.sin(t*45)*lp(t,tb-.2,K[0]-.2)*(t<K[0]-.15);b=camada(b,c,-.30*y*.6+tq,y,1,900,200,-6*al)
    for i,k in enumerate(K):
        q=t-k;f_=1+.35*i;onda(b,430,1160,q,560*f_,.30,(246,190,255),64,16,.9);po(b,q,1190,30+14*i,(190,130,220))
        if 0<=q<.8:
            R=random.Random(20+i)
            for j in range(26):
                a=R.uniform(-3.0,-.15);v=R.uniform(260,760)*f_;X=430+260*math.cos(a)+v*math.cos(a)*q;Y=1150+v*math.sin(a)*q+1500*q*q;s_=R.choice([10,14,20,26])
                if Y<1330:px(b,X//4*4,Y//4*4,s_,(120,64,120));px(b,X//4*4,Y//4*4,s_//2,(255,170,170))
        if 0<=q<.05:b=cv2.add(b,np.full_like(b,34+16*i))
    if t>fim:subir(b,180,1000,60,t,20,500,k=.6)
    poeira(b,t,24);s=sum(sac(t-k,20+8*i,.35) for i,k in enumerate(K))
    if t<K[0]-.3:e=lp(t,.1,tm);return cam(b,560,640+60*e,1.10+.10*e,0,s)
    z=1.20+.14*n+.05*max(0,t-fim);return cam(b,480,860+40*n,z,s*.4,s)
# ---- 9. Silencio
RC9=[[(312,985),(326,1040),(312,1085),(330,1112),(306,1150),(300,1185)],[(312,1288),(332,1325),(292,1365),(290,1400),(255,1442),(238,1492)]]
def c9(t):
    ts,ta,tl,tr,tsu,tt_,tp,tre=w(9,'Silêncio'),w(9,'A'),w(9,'luz'),w(9,'rachadura'),w(9,'sumiu'),w(9,'Tito'),w(9,'parou'),w(9,'respirar');b=A3(9).copy();ap=lp(t,tr+.1,tsu+.30);luz=(1-ap)*(.75+.12*math.sin(t*5))
    if luz>.02: # a luz ainda viva; some do trono para a borda
        y0=980+520*ap
        z=b.copy();R=random.Random(3)
        for l in RC9:
            p=[];zz=0
            for (x0,ya),(x1,yb) in zip(l,l[1:]):
                for u in np.linspace(0,1,9)[:-1]:zz=max(-7,min(7,zz+R.uniform(-6,6)));p.append((x0+(x1-x0)*u+zz,ya+(yb-ya)*u))
            for x,y in p:
                if y>=y0:glow(z,x,y,72,(150,50,255),.045)
            q=np.int32([v for v in p if v[1]>=y0])
            if len(q)>1:cv2.polylines(z,[q],False,(170,60,240),9);cv2.polylines(z,[q],False,(250,190,255),4)
        cv2.addWeighted(z,min(1,luz*1.2),b,1-min(1,luz*1.2),0,b);glow(b,300,1200,760,(120,40,220),.26*luz);glow(b,540,560,700,(90,40,190),.16*luz)
    vivo=1-lp(t,tp+.05,tp+.35) # respirar para; ate a chama para
    b=respira(b,(300,790,800,1300),t if vivo>0 else 0,11*vivo,3.2);b=fogo(b,(168,1118,285,1206),t,8*vivo+.8);glow(b,215,1180,260,(255,150,50),.30*(fl(t) if vivo>.3 else .95));glow(b,280,1330,380,(255,120,40),.12)
    b=vento(b,(435,645,655,790),t,5*vivo,0,2);ol=0 if t<tp else 4*(lp(t,tre,tre+.12)-2*lp(t,tre+.75,tre+.87)+lp(t,tre+1.3,tre+1.4))
    if abs(ol)>.1:b=deform(b,(506,786,544,814),lambda ux,uy:(-ol*jan(ux,uy),0*ux));b=deform(b,(556,786,592,814),lambda ux,uy:(-ol*jan(ux,uy),0*ux))
    for x in (526,572):palp(b,x,800,15,11,pc(t,(ts+.5,tt_+.1)),(206,104,84))
    if t<tsu+.35:puf(b,560,870,t,1.3,.0,.4,-.5,30,(170,150,200),.35)
    R=random.Random(7) # poucas particulas, caindo devagar ate parar
    for i in range(22):
        y=R.uniform(200,1300)+40*min(t,tp+.4);k=.30+.2*math.sin(i);X,Y=int((R.uniform(100,980)+14*math.sin(min(t,tp+.4)+i))//2*2),int(y//2*2);p=b[Y:Y+6,X:X+6];p[:]=np.uint8(p*(1-k)+np.array((170,130,120))*k)
    if t<tl-.05:return cam(b,540,800,1.02+.05*t)
    if t<tt_-.12:e=ez((t-tl+.05)/.5);return cam(b,540-190*e,800+330*e,1.07+.75*e)
    q=t-tt_+.12;return cam(b,548,850,2.3+.18*q+.45*lp(t,tp,DU[9]))
# ---- 10. Tres batidas de volta
def f10():
    if 'f10' not in S:
        f=FU('10',10,['tito10']+[f'p10{i}' for i in range(len(P10))]).copy();a=A3(10);m=larga('tito10',25);c_=m&(YY>1205)&(YY<1330);S['f10']=grao(c_,a[1312+tri(YY-1312,30),XX],f)
    return S['f10']
def c10(t):
    tl,tb,td,tv,t3,tba,tvo=w(10,'lá'),w(10,'baixo'),w(10,'devagar'),w(10,'vieram'),w(10,'três'),w(10,'batidas'),w(10,'volta');K=(t3+.02,tba+.18,tvo+.10);h=bate(t,K,.55);n=sum(lp(t,k,k+.10) for k in K)
    if 'nu10' not in S:
        q=np.clip((A3(10).min(2).astype(np.float32)-130)/90,0,1)*(XX>290)*(XX<425)*(YY>915);S['nu10']=cv2.GaussianBlur(q,(0,0),2)[...,None];S['ap10']=cv2.GaussianBlur(np.float32(cv2.dilate(np.uint8(q*255),np.ones((7,7),np.uint8))/255.),(0,0),3)[...,None]
    q=S['ap10']*(1-min(1,n));f=f10();f=(f*(1-q)+np.float32((96,24,160))*q).astype(np.uint8) if n<1 else f;lz=.10+.10*lp(t,tb,tv)+.24*n+.18*h;lz=min(1.,lz);d=cv2.transform(f,np.float32([[.10,.03,.02],[.02,.10,.03],[.05,.05,.22]]));b=cv2.addWeighted(f,lz,d,1-lz,0)
    sobe=1500-620*lp(t,tl,tv) # um fio de luz sobe devagar pela rachadura
    fx=np.clip((YY-sobe)/60.,0,1)[...,None]*S['nu10']*(1-lp(t,K[0],K[0]+.1)*.0);k=(.55+.15*math.sin(t*6))*(1 if n<.5 else 1);b=np.clip(b+fx*np.float32((200,90,255))*k*(1-lz*.7),0,255).astype(np.uint8);glow(b,345,1350,300,(170,60,255),.22*lp(t,tl,tv))
    raios(b,t,.08*n+.55*h,360,1050,1000);glow(b,360,1180,620,(190,80,255),.10*n+.34*h);janneve(b,10,t,(412,30,662,420));b=pano2(b,246,160,338,388,t,7,0);b=pano2(b,738,160,830,388,t,7,1.6)
    b=pedrinhas(b,'p10',P10,lambda i:((150-60*(i%3))*0+[340,390,190,90,50,20,0][i]*(1-lp(t,K[0]+.05*i,K[1]+.3))-(26*math.sin(t*2.2+i)+20)*(n/3)-60*h*((i%3)+1)/3,25*math.sin(t*1.6+i*2)*(n/3)),False,.35+.65*min(1,n/2+.4*h))
    # Tito inclina para olhar; na ultima batida cai para tras
    r1,r2,r3=(lp(t,k,k+.22) for k in K);dx=-70+18*r1+18*r2+34*r3;rot=5-1.2*r1-1.3*r2-2.5*r3+.8*math.sin(t*2);dy=-30*math.sin(math.pi*min(1,max(0,(t-K[2])/.3)));c=CT('tito10')[0]
    c=deform(c,(940,800,1079,1210),lambda ux,uy:(9*np.sin(t*4+uy*4)*jan(ux,uy),12*np.sin(t*4.4+ux*3)*jan(ux,uy)));c=vento(c,(785,685,995,800),t,6+5*h,0,3);bo=.15*lp(t,tb,tv)+.3*r1+.25*r2+.3*r3;c=fecha(c,(808,825,866,882),46*(1-min(1,bo)));c=respira(c,(700,890,960,1190),t,7,4)
    if n<.5:palp(c,833,800,15,17,pc(t,(tl+.3,tv-.2)),(224,120,140));palp(c,875,806,17,16,pc(t,(tl+.3,tv-.2)),(230,130,140))
    lc=min(1.,.42+.20*n+.12*h);c=c.copy();c[...,:3]=esc(c[...,:3].copy(),lc);som_chao(b,760+dx,1300,300,18,.55);b=camada(b,c,dx+1.5*math.sin(t*43)*min(1,n),dy,1,960,1300,rot)
    for i,k in enumerate(K):
        onda(b,360,1330,t-k,560+160*i,.26,(246,190,255),70,16,1.0);po(b,t-k,1330,26+10*i,(190,120,240))
        if 0<=t-k<.05:b=cv2.add(b,np.full_like(b,30+20*i))
    subir(b,360,1200,70,t,40,900,k=min(1,.15+.3*n));poeira(b,t,30);s=sum(sac(t-k,16+7*i,.45) for i,k in enumerate(K))
    if t<tv-.15:e=lp(t,0,tv-.15);return cam(b,360+20*e,1210-60*e,1.95-.15*e,0,s)
    e=ez((t-tv+.15)/.45);g=ez((t-K[2]-.35)/.6);return cam(b,380+160*e+260*g,1150-210*e-20*g,1.8-.68*e+.62*g+.02*n,s*.4,s)
# ---- 11. Voz de gente
def f11():
    if 'f11' not in S:
        f=FU('11',11,['cab11']).copy();a=A3(11);m=larga('cab11',27);k=m&(YY>1010);f=grao(k&(XX>300),a[1210+tri(YY-1210,60),XX],f);k=m&(YY<1040)&(YY>600);S['f11']=grao(k,(a[606+tri(YY-606,18),20+tri(XX-20,500)]*np.clip(1.0-(YY-606)/900.,.45,1)[...,None]).astype(np.uint8),f)
    return S['f11']
def c11(t):
    te,tr,tra,to,tv,tro,tf,tv2,tg=w(11,'encostou'),w(11,'rosto'),w(11,'rachadura'),w(11,'ouviu'),w(11,'voz'),w(11,'Rouca'),w(11,'fraca'),w(11,'Voz',1),w(11,'gente');b=f11().copy();V_=[tv,tro,tf,tv2,tg];h=bate(t,V_,.6);vz=lp(t,to-.1,tv);b=fogo(b,(755,395,935,528),t,9+6*bate(t,(tg,),.6));glow(b,810,480,260,(255,150,50),.38*fl(t)+.25*bate(t,(tg,),.8))
    pulsa(b,11,-.25+.10*math.sin(t*4)+.65*h,(0,1000,440,1430));glow(b,200,1100,300,(190,70,255),.12+.30*h)
    enc=lp(t,te-.1,tr+.15);q=max(0,t-tr-.15);c=CT('cab11')[0];c=vento(c,(0,620,440,860),t,7,0,2.0);c=vento(c,(0,800,190,1050),t,5,1,2.0)
    bl=pc(t,(.35,tra+.35,tf+.35))*.6;
    if bl>0:ct=c.transpose(1,0,2).copy();palp(ct,872,291,35,22,bl,(232,112,104));palp(ct,990,290,30,22,bl,(224,96,140));c=ct.transpose(1,0,2).copy()
    ar=lp(t,tv-.05,tv+.1)*.6+.7*lp(t,tg-.05,tg+.08) # sobrancelhas sobem e os olhos abrem
    c=deform(c,(215,800,285,945),lambda ux,uy:(9*ar*jan(ux,uy),0*ux));c=deform(c,(215,945,280,1040),lambda ux,uy:(8*ar*jan(ux,uy),0*ux));c=deform(c,(255,830,335,915),lambda ux,uy:((ux-.5)*-16*ar*jan(ux,uy),(uy-.5)*-16*ar*jan(ux,uy)));c=deform(c,(255,955,330,1030),lambda ux,uy:((ux-.5)*-14*ar*jan(ux,uy),(uy-.5)*-14*ar*jan(ux,uy)))
    c=deform(c,(385,890,450,1010),lambda ux,uy:((ux-.5)*-18*lp(t,tg,tg+.2)*jan(ux,uy),0*ux))
    b=camada(b,c,0,-8*(1-enc)+3*math.exp(-q*8)*math.sin(q*25)*(q>0),1,500,930,-13*(1-enc)+.35*math.sin(t*1.6)*enc) # camada gira: negativo levanta a cabeca
    b=deform(b,(300,1050,680,1220),lambda ux,uy:(4*lp(t,tg-.1,tg+.1)*math.sin(t*30)*max(0,1-(t-tg))*jan(ux,uy),(5*math.sin(t*2)-9*lp(t,tf,tf+.2))*jan(ux,uy)*(1-ux)));b=respira(b,(480,700,1060,1040),t,10,2.0)
    # a voz sobe da rachadura ate o ouvido, tremida
    for i,k in enumerate(V_):
        am=(1,.75,.45,.9,1.2)[i]
        for j in range(4):
            u=(t-k-.13*j)/1.0
            if 0<u<1:
                r=30+270*u
                for a in np.linspace(math.pi*1.18,math.pi*1.92,int(10+18*u)):
                    if (int(a*40)+int(t*15)+j)%5==0 and i in(1,2):continue
                    kk=min(1,am*(1-u)**1.3)*.85;X,Y=int(225+r*math.cos(a)+4*math.sin(a*9+t*20))//5*5,int(1085+r*.9*math.sin(a))//5*5;s_=int(7+6*kk);v=b[Y:Y+s_,max(0,X):max(0,X+s_)]
                    if v.size:v[:]=np.uint8(v*(1-kk)+np.array((246,196,255))*kk)
    subir(b,200,1120,70,t,20,330,k=.35+.5*vz);poeira(b,t,24);s=sac(t-tr-.15,6,.2)+sac(t-tg,6,.3)
    if t<to-.1:e=lp(t,0,tr+.2);return cam(b,440-60*e,900+20*e,1.20+.18*e,0,s)
    if t<tv2-.1:e=ez((t-to+.1)/.6);return cam(b,380-90*e,920+20*e,1.38+.50*e+.05*(t-to),0,s)
    q=t-tv2+.1;return cam(b,300,920,2.35+.12*q,0,s)
# ---- 12. Pai?
def rosto12(t,sus,bl):
    b=A3(12).copy();q=int(t*15)/15;b=vento(b,(0,0,1080,620),t,12,0,1.7);b=vento(b,(0,560,220,960),t,7,1,2.0)
    dx,dy=2.2*math.sin(q*23)+0,1.6*math.sin(q*29);b=deform(b,(280,752,468,892),lambda ux,uy:(dx*jan(ux,uy)-(ux-.55)*22*sus*jan(ux,uy),dy*jan(ux,uy)-(uy-.5)*24*sus*jan(ux,uy)));b=deform(b,(640,742,828,882),lambda ux,uy:(dx*jan(ux,uy)-(ux-.40)*22*sus*jan(ux,uy),dy*jan(ux,uy)-(uy-.5)*24*sus*jan(ux,uy)))
    b=deform(b,(200,590,500,760),lambda ux,uy:(0*ux,(14*sus+3*math.sin(t*1.9))*jan(ux,uy)*(.4+ux)));b=deform(b,(580,590,890,760),lambda ux,uy:(0*ux,(14*sus+3*math.sin(t*1.9))*jan(ux,uy)*(1.4-ux)))
    b=fecha(b,(430,1090,730,1210),16*(1-sus)*.9-22*sus+5*math.sin(t*2.3));palp(b,372,822,90,66,bl,(206,78,104));palp(b,737,812,94,66,bl,(206,78,104));return b
def brecha12(t,q):
    "perto da rachadura: a palavra sobe"
    b=f6().copy();h=max(0,1-q/.9);b=esc(b,.55+.35*h);pulsa(b,6,-.10+.95*h,(480,400,1080,1420));chamag(b,384,642,190,.25+.6*h,t);glow(b,770,900,480,(200,80,255),.25+.45*h)
    for i in range(3):onda(b,770,900,q-.16*i,420,.6,(240,180,255),50,12,.9)
    subir(b,770,900,80,t,30,520,k=.9);u=min(1,q/1.1);g=tt('PAI?','ps',30,(255,232,255),3,4);z=.50+.42*ez(u*1.4);g=cv2.resize(g,None,fx=z,fy=z,interpolation=0);cola(b,g,745+4*math.sin(t*19)-g.shape[1]/2,820-190*ez(u)-g.shape[0]/2,min(1,q*9));return cam(b,700,800,1.45+.12*q,0,sac(q,9,.3))
def c12(t):
    te,td,tp,tes,ti,tpe,tpa=w(12,'Ela'),w(12,'disse'),w(12,'palavra'),w(12,'esperou'),w(12,'inteira'),w(12,'perguntar'),w(12,'pai');cA,cB=tpa-.06,tpa+1.0
    if cA<=t<cB:return brecha12(t,t-cA)
    d=t>=cB;q=t-cB;sus=lp(t,td,tp)*.45 if not d else 1.;h=bate(t,(td,tp),.7) if not d else max(0,1-q/1.2);b=rosto12(t,sus,pc(t,(tes+.05,cB+.55)))
    pulsa(b,12,-.30+.8*h,(0,1335,1080,1480));glow(b,560,1400,760,(190,70,255),.14+.34*h+.03*math.sin(t*5));glow(b,60,560,420,(255,150,60),.10*fl(t))
    lagrima(b,(318,896),(336,1090),(t-tp-.1)/1.1,18);lagrima(b,(790,884),(800,1080),(t-ti)/1.1,18)
    if d:lagrima(b,(318,896),(336,1100),(q-.15)/.9,20);lagrima(b,(790,884),(800,1090),(q-.45)/.9,20);lagrima(b,(318,896),(336,1100),(q-1.1)/.9,20)
    subir(b,560,1380,260,t,26,900,k=.6);poeira(b,t,20)
    if not d:return cam(b,560,800+20*lp(t,0,tpa),1.04+.045*t)
    return cam(b,556,850,1.42+.10*q,1.4*math.sin(t*37)*max(0,1-q),0)
# ---- 13. Quem esta debaixo do trono?
def palp13(b,t,t0):
    a=lp(t,t0,t0+.15)
    if a>0:b[:640]=(b[:640]*(1-(.60*a)*np.linspace(1,0,640)[:,None,None])).astype(np.uint8);cen(b,tt('COMENTE O','px700',30,CL,3),540,210-int(20*(1-a)),a);cen(b,tt('SEU PALPITE','px700',38,Y2,3),540,325-int(20*(1-a)),a)
def c13(t):
    tq,td,tt_,tc,tp,tm=w(13,'Quem'),w(13,'debaixo'),w(13,'trono'),w(13,'Comenta'),w(13,'palpite'),w(13,'melhores');T=DU[13];K=(td,td+.34,td+.68,tm+.10,tm+.44,tm+.78,T-1.05);b=A3(13).copy();ex=bate(t,K,.45)
    def fx(y): # cada batida desce do trono pela rachadura
        r=np.full(y.shape,-.42,np.float32)
        for k in K:
            q=t-k
            if 0<=q<1.3:r+=1.25*np.exp(-((y-(570+1150*q))/95.)**2)*(1-q/1.3)+.55*max(0,1-q/.35)*np.exp(-((y-600)/120.)**2)
        return r
    pulsa(b,13,0,(380,565,640,1560),fx);janneve(b,13,t,(470,150,606,400));b=pano2(b,385,285,428,396,t,4);b=pano2(b,652,285,695,396,t,4,1.4);glow(b,540,575,210,(190,80,255),.22+.60*ex)
    b=fogo(b,(528,856,568,890),t,4);glow(b,546,880,130,(255,170,70),.45*fl(t));b=respira(b,(572,830,700,945),t,4,2.2);b=deform(b,(576,795,646,850),lambda ux,uy:(3*math.sin(t*1.3)*jan(ux,uy),0*ux));b=deform(b,(620,860,700,945),lambda ux,uy:(3*np.sin(t*2+uy*4)*jan(ux,uy),0*ux))
    for k in K:
        q=t-k;onda(b,540,640,q,330,.30,(230,170,255),44,8,.9)
        if 0<=q<.4:b=deform(b,(395,735,498,790),lambda ux,uy:(0*ux,16*abs(math.sin(q*16))*max(0,1-q/.4)*jan(ux,uy)))
    subir(b,540,600,60,t,24,360,k=.4+.4*min(1,ex));poeira(b,t,46);s=sum(sac(t-k,9,.3) for k in K)
    e=ez((t-tc+.35)/1.3);z=(2.25-.10*(t-tq))*(1-e)+(1.03+.022*max(0,t-tc))*e;b=cam(b,540,590+40*lp(t,td,tt_)+200*e,z,0,s)
    palp13(b,t,tc);r=T-t;return esc(b,max(0,r/.45)) if r<.45 else b
CE={i:globals()[f'c{i}'] for i in range(1,14)}
def quadro(k,t):
    fr=np.ascontiguousarray(CE[k](t)).copy()
    if k in(4,9) and t<.25:fr=esc(fr,t/.25)
    if k in(3,8) and DU[k]-t<.2:fr=esc(fr,max(0,(DU[k]-t)/.2))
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
        f3();porta6(0,0,(9,));L=[cv2.resize(x,(432,768),interpolation=cv2.INTER_AREA) for x in (f1(),f2(),np.uint8(S['s3']),f4(),f6(),S['pt6'],f7(),f8(),f10(),f11())];cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[:5]),np.hstack(L[5:])])[...,::-1])
    else:
        for k in map(int,sys.argv[1:]):
            o=f'{EP}c{k:02d}.mp4';p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',o+'.tmp.mp4'],stdin=subprocess.PIPE)
            for i in range(round(DU[k]*30)):p.stdin.write(quadro(k,i/30).tobytes())
            p.stdin.close();assert p.wait()==0;os.replace(o+'.tmp.mp4',o);print(k,DU[k],flush=True)
