from c2 import *
import c2
J=json.load(open('/home/claude/vz/f.json'))
# duracao da cena, [(inicio no video, take, corte de, corte ate)]
D={1:4.9,2:7.2,3:8.3,4:4.2,5:8.2,6:8.1,7:5.1,8:6.1}
VO={1:[(.3,0,9)],2:[(.3,0,3.12),(5.05,3.12,9)],3:[(.3,0,9)],4:[(.4,0,9)],5:[(.3,0,9)],6:[(.35,0,9)],7:[(.35,0,9)],8:[(.25,0,9)]}
TX={1:[(0,'Este reino tem zero seguidores.'),(2.1,'E aqui, cada seguidor'),(3.26,'entra numa guerra.')],
2:[(0,'Tudo começou'),(.6,'quando o rei tentou'),(1.66,'dizer uma última palavra.'),(3.12,'E morreu no meio dela.')],
3:[(0,'A filha, Íria,'),(.66,'jura que ouviu o nome dela.'),(2.42,'O filho, Noro,'),(3.2,'jura que ouviu o dele.'),(4.56,'E nenhum dos dois soltou a coroa.')],
4:[(0,'Em uma só noite,'),(1.0,'um muro partiu a cidade ao meio.')],
5:[(0,'E é o seu nome'),(.64,'que decide o seu lado.'),(2.02,'Da letra A até a letra I,'),(3.38,'você é de Aldrava.'),(4.74,'Da letra J até a letra Z,'),(6.24,'você é de Norvão.')],
6:[(0,'Por enquanto, está tudo no escuro.'),(1.88,'Mas a cada novo seguidor,'),(3.22,'o seu povo cresce.'),(4.56,'Mais casas,'),(5.52,'mais muralhas,'),(6.3,'mais soldados.')],
7:[(0,'Até alguém descobrir'),(.98,'o que está batendo'),(2.08,'debaixo do trono.')],
8:[(0,'Segue a página'),(.72,'e comenta o seu nome.'),(2.16,'No próximo episódio,'),(3.52,'o portão fecha.')]}
def real(k,x):
    for st,a,b in VO[k]:
        if a<=x<b: return st+x-a
    st,a,b=VO[k][-1];return st+x-a
CP={}
for k,l in TX.items():
    Lc=[]
    for i,(a,tx) in enumerate(l):
        t0=real(k,a);cut=next(c for c in VO[k] if c[1]<=a<c[2]);e=min(cut[2],J[str(k)]['d'])
        t1=real(k,l[i+1][0]) if i+1<len(l) and l[i+1][0]<cut[2] else cut[0]+e-cut[1]+.3
        Lc.append((t0,t1,tx))
    CP[k]=Lc
_q={}
COR={'Aldrava':(255,176,72),'Íria':(255,176,72),'Norvão':(128,186,255),'Noro':(128,186,255)};AM=(255,220,120);DEST=('zero','guerra','última','morreu','coroa','muro','nome','letra','A','I','J','Z','seguidor','cresce','casas','muralhas','soldados','batendo','Segue','comenta','portão','noite')
def lin(l):
    if l in _q:return _q[l]
    f=font('px700',24);ws=l.split();im=[];x=6
    for w in ws:
        p=w.strip('.,');c=COR.get(p,AM if p in DEST else (255,250,235))
        i=Image.new('1',(int(f.getlength(w))+8,42));d=ImageDraw.Draw(i);d.fontmode='1'
        if p=='Z':
            bb=f.getbbox('T');y0,y1=bb[1]+4,bb[3]+3
            for q in range(y1-y0+1): X=11-round(9*q/(y1-y0));d.rectangle((X-1,y0+q,X+2,y0+q),fill=1)
            d.rectangle((1,y0,13,y0+2),fill=1);d.rectangle((1,y1-2,13,y1),fill=1)
            if w!=p:d.text((14,4),w[1:],fill=1,font=f)
        else:d.text((1,4),w,fill=1,font=f)
        m=np.array(i);xs=np.nonzero(m.any(0))[0];m=m[:,:xs.max()+1];im.append((x,m,c));x+=m.shape[1]+6
    a=np.zeros((42,x+6,4),np.uint8);al=np.zeros(a.shape[:2],bool)
    for X,m,c in im: al[:,X:X+m.shape[1]]|=m
    q=al.copy()
    for dx in range(-2,3):
        for dy in range(-2,4): q|=V.shift(al,dx,dy)
    a[q]=(14,8,22,255)
    for X,m,c in im: a[:,X:X+m.shape[1]][m]=(*c,255)
    _q[l]=x4(a);return _q[l]
from PIL import Image,ImageDraw
def two(t):
    f=font('px700',24)
    if f.getlength(t)<225:return [t]
    w=t.split();b=min(range(1,len(w)),key=lambda i:max(f.getlength(' '.join(w[:i])),f.getlength(' '.join(w[i:]))));return [' '.join(w[:b]),' '.join(w[b:])]
def leg(fr,k,t):
    for a,b,tx in CP[k]:
        if a<=t<b:
            ls=two(tx);y=1500-100*(len(ls)-1)-(10 if t-a<.07 else 0)
            for l in ls: s=lin(l);cola(fr,s,(W-s.shape[1])//2,y);y+=100
def mp(t,pts): return float(np.interp(t,[p[0] for p in pts],[p[1] for p in pts]))
def cen(fr,g,cx,y,k=1.): cola(fr,g,cx-g.shape[1]//2,y,k)
Tt={}
def tt(s,f,z,c,ob=2,k=4):
    q=(s,f,z,c,ob,k)
    if q not in Tt:Tt[q]=x4(texto(s,f,z,c,ob=ob),k)
    return Tt[q]
CL=(255,250,235);OR=(255,196,84);AZ=(150,204,255)
def tochas(b,src,t,kf=1.,r=200):
    for i,(x,y) in enumerate(FO): flama(b,src,x*K,(y-34)*K,(y+22)*K,30,t,i,7);glow(b,x*K,y*K,r,(255,130,40),kf*(.42*fl(t,i)))
    for i,(x,y) in enumerate(FA): flama(b,src,x*K,(y-34)*K,(y+22)*K,30,t,i+9,7);glow(b,x*K,y*K,r,(40,120,255),kf*(.5*fl(t,i+9)))
G=.3+3.64
def s1(t):
    if 'cid' not in S:S['cid']=L('cidade')
    d=S['cid'];b=d.copy();e=lp(t,G-.15,G+.1);tochas(b,d,t,.7+1.1*e,int(200+90*e))
    j=14*math.sin(t*80)*max(0,1-(t-G)/.5) if t>G else 0
    b=cam(b,540,800,1.02+.10*lp(t,0,4)+.10*e,0,j)
    b[:640]=(b[:640]*np.linspace(.35,1,640)[:,None,None]).astype(np.uint8)
    if t>G and t<G+.1:b=cv2.add(b,np.full_like(b,60))
    cen(b,tt('ESTE REINO TEM','px700',28,CL),540,215);z=tt('0','px700',80,(255,220,120),3);p=0 if t>.12 else 20;cen(b,z,540,310-p);cen(b,tt('SEGUIDORES','px700',28,CL),540,600);return b
def s2(t):
    if t<1.25: return c1(3.2+t*1.4)
    return c2_(mp(t,[(1.25,3.1),(1.9,4.45),(2.5,4.8),(3.35,5.1),(4.3,6.05),(5.9,7.25),(6.8,8.4),(7.2,8.8)]))
c2_=c2.c2
def s3(t): return c3(mp(t,[(0,0),(2.65,2.85),(4.8,5.2),(5.2,5.9),(6.7,8.0),(8.3,9.6)]))
def s4(t): return c4(mp(t,[(0,2.0),(.5,2.6),(3.1,8.0),(4.2,9.1)]))
NM5=[('ANA',0,.25),('MARIA',1,.5),('BRUNO',0,.8),('JOÃO',1,1.05)]
def s5(t):
    s=L_('split');b=s.copy()
    for x0,x1,p in ((88,460,0),(622,1000,1.7)): b=deform(b,(x0-14,44,x1+14,520),lambda ux,uy:(12*np.sin(2.4*t+p+uy*4)*uy*np.clip(1-uy,0,.25)*4*np.sin(np.pi*ux)**.5,0*ux))
    b=respira(b,(0,560,534,1560),t,7,1.9);b=respira(b,(546,560,1080,1560),t,7,1.7,1.5)
    tA,tJ,tF=2.3,5.0,7.4
    kl=.62+.38*lp(t,tA-.1,tA+.1)-.66*lp(t,tJ-.1,tJ+.15)+.66*lp(t,tF,tF+.2);kr=.62-.34*lp(t,tA-.1,tA+.1)+.72*lp(t,tJ-.1,tJ+.15)
    o=np.zeros_like(b);o[:,:540]=esc(b[:,:540].copy(),kl);o[:,540:]=esc(b[:,540:].copy(),kr)
    glow(o,120,760,520,(255,120,30),max(0,kl-.6)*.6*fl(t));glow(o,960,760,520,(40,110,255),max(0,kr-.6)*.7*fl(t,4));o[:,535:545]=(10,4,20)
    pe=np.linspace(0,1,260)[:,None,None];o[1160:1420]=(o[1160:1420]*(1-.62*pe)).astype(np.uint8);o[1420:]=esc(o[1420:],.38)
    for tx,x,t0,y,f,z,c in (('A - I',268,tA,1226,'ps',16,CL),('ALDRAVA',268,3.68,1090,'px700',28,OR),('J - Z',812,tJ,1226,'ps',16,CL),('NORVÃO',812,6.54,1090,'px700',28,AZ)):
        if t>t0: cen(o,tt(tx,f,z,c),x,y-int(24*(1-lp(t,t0,t0+.12))))
    for nm,z,t0 in NM5:
        q=(t-t0)/1.05
        if 0<=q<1: g=tt(nm,'ps',16,AZ if z else OR);cen(o,g,540+(272 if z else -272)*ez((q-.2)/.5),170+900*q*q+60*q)
        elif 1<=q<1.3: glow(o,812 if z else 268,1130,260,(70,130,255) if z else (255,150,40),1.1*(1-(q-1)/.3))
    return o
def L_(n):
    if ('i',n) not in S:S[('i',n)]=L(n)
    return S[('i',n)]
CASA=[('ANA',0,250,430),('LUCAS',1,930,560),('GABI',0,120,1000),('PEDRO',1,720,520),('CAIO',0,330,560),('SOFIA',1,760,1130),('IGOR',0,90,480),('RAFA',1,1000,1030),('ELISA',0,300,860),('NINA',1,850,900)]
def s6(t):
    if t>=7.12-.15+.0 and False:pass
    tm,ts=5.87,6.65
    if t>=ts: # soldados: os dois comandantes
        q=t-ts;b=cam(L_('split'),540,700,1.55-.25*lp(q,0,1.2),10*math.sin(q*60)*max(0,1-q/.25),0);b[1100:]=(b[1100:]*np.linspace(1,.3,820)[:,None,None]).astype(np.uint8);return b
    if t>=tm:
        q=t-tm;b=L_('porta').copy();src=b.copy();[flama(b,src,x,752,892,56,t,sd,11) for x,sd in ((104,0),(979,3))];return cam(b,540,420+120*(1-q),1.5-.12*q,0,14*math.sin(q*60)*max(0,1-q/.25))
    if 'cel' not in S:
        r=np.random.default_rng(9);pt=np.array([(x+r.uniform(-45,45),y+r.uniform(-45,45)) for y in range(0,1700,135) for x in range(40,1100,135)]);Y,X=np.mgrid[0:H:6,0:W:6].astype(np.float32)
        d=np.stack([np.hypot(X-a,Y-c) for a,c in pt]);ix=d.argmin(0);A,Bq=np.array(FO[3])*K,np.array(FA[2])*K
        ds=np.array([min(math.hypot(*(p-A)),math.hypot(*(p-Bq))) for p in pt]);ds=ds/ds.max();S['cel']=cv2.resize(ds[ix].astype(np.float32),(W,H),interpolation=0)
        m=L('muro');g=cv2.cvtColor(m,cv2.COLOR_RGB2GRAY);S['esc']=cv2.merge([esc(g,.10),esc(g,.08),esc(g,.20)])
    m=L_('muro');b=m.copy();tochas(b,m,t,1.);b0=S['esc'].copy()
    for (x,y),c in ((FO[3],(255,130,40)),(FA[2],(40,120,255))):
        x,y=int(x*K),int(y*K);x0,x1,y0,y1=max(0,x-42),min(W,x+42),max(0,y-60),y+50;yy,xx=np.mgrid[y0:y1,x0:x1];k_=np.clip(1.25-1.25*np.hypot((xx-x)/46,(yy-y+4)/58),0,1)[...,None];b0[y0:y1,x0:x1]=cv2.max(b0[y0:y1,x0:x1],(b[y0:y1,x0:x1]*k_).astype(np.uint8));glow(b0,x,y,230,c,.5*fl(t))
    p=1.02*max(0,min(1,(t-2.2)/3.3))**1.25;c=S['cel'];mk=(c<p-.001).astype(np.uint8) if t>2.2 else np.zeros((H,W),np.uint8)
    o=np.where(mk[...,None]>0,b,b0)
    nv=((c<p)&(c>p-.05)&(mk>0));nv[1330:]=False
    if t>2.2 and nv.any(): o[nv]=cv2.add(o,np.full_like(o,26))[nv]
    for i,(n,z,x,y) in enumerate(CASA):
        t0=2.35+.3*i
        if t>t0:q=lp(t,t0,t0+.12);g=tt(n,'ps',8,AZ if z else OR,1,5);cen(o,g,min(max(x,g.shape[1]//2+30),W-g.shape[1]//2-30),y-int(30*q),q)
    return cam(o,540,760,1.25-.23*lp(t,1.8,5.6))
V.KN=(2.0,3.0,4.05)
def s7(t): return c7(t)
def s8(t):
    b=c6(t+.45);g=tt('COMENTE O','px700',30,CL,3);h=tt('SEU NOME','px700',44,(255,220,120),3);a=lp(t,.85,1.0)
    if a>0: b[:560]=(b[:560]*(1-(.55*a)*np.linspace(1,0,560)[:,None,None])).astype(np.uint8);cen(b,g,540,210-int(20*(1-a)),a);cen(b,h,540,325-int(20*(1-a)),a)
    if t>5.75:b=esc(b,max(0,1-(t-5.75)/.2))
    return b
SF={1:s1,2:s2,3:s3,4:s4,5:s5,6:s6,7:s7,8:s8}
def q3(k,t):
    fr=np.ascontiguousarray(SF[k](t)).copy();fo={2:.3,7:.12}.get(k,0);fi={7:.35}.get(k,0)
    if fi and t<fi:fr=esc(fr,t/fi)
    if fo and t>D[k]-fo:fr=esc(fr,max(0,(D[k]-t)/fo))
    leg(fr,k,t);return fr
if __name__=='__main__':
    k=int(sys.argv[1]);n=round(D[k]*FPS);o=f'v3/c{k}.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',o],stdin=subprocess.PIPE)
    for i in range(n):p.stdin.write(q3(k,i/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0:os.rename(o,f'v3/c{k}.mp4');print(k,n)
