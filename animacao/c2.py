import cv2,numpy as np,math,random,sys,os,subprocess,json
import cenas as V
from arte import texto,font
cv2.setNumThreads(1)
C=V.C;FPS=30;W,H=1080,1920;K=1080/941;Q=1.2
def L(n): 
    a=cv2.imread(f'/home/claude/g/{n}.png',-1);return a[...,::-1].copy() if a.shape[2]==3 else cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA)
lp,ez=V.lp,V.ez
def fl(t,s=0): k=int(t*12)+s*31; return .88+.12*math.sin(k*1.7)+.07*math.sin(k*4.1)
_G={}
def glow(fr,x,y,r,c,k):
    x,y,r=int(x),int(y),int(r)
    if r not in _G:
        q=max(8,r//4);Y,X=np.mgrid[-q:q,-q:q];g=np.clip(1-np.hypot(X,Y)/q,0,1)**2;_G[r]=cv2.resize((g*255).astype(np.uint8),(2*r,2*r))
    X0,Y0,X1,Y1=max(0,x-r),max(0,y-r),min(W,x+r),min(H,y+r)
    if X1<=X0 or Y1<=Y0 or k<=0:return
    g=_G[r][Y0-y+r:Y1-y+r,X0-x+r:X1-x+r];a=cv2.merge([cv2.convertScaleAbs(g,alpha=k*v/255) for v in c]);fr[Y0:Y1,X0:X1]=cv2.add(fr[Y0:Y1,X0:X1],a)
def flama(fr,src,x,y0,y1,hw,t,sd=0,A=9):
    """balanca a chama desenhada; base fica parada"""
    x,y0,y1,hw=int(x),int(y0),int(y1),int(hw);h=y1-y0;tt=int(t*12)/12
    X0,X1=max(0,x-hw),min(W,x+hw);Y0=max(0,y0)
    Y,X=np.mgrid[Y0:y1,X0:X1].astype(np.float32);u=np.clip((y1-Y)/h,0,1);tp=np.clip(1.6-1.6*np.abs(X-x)/hw,0,1)*np.clip((Y-y0)/14+.0,0,1)
    dx=A*np.sin(tt*9+sd+np.floor(u*7)*.9)*u*tp;dy=A*1.3*(math.sin(tt*13+sd*2)*.6-.2)*u*tp
    fr[Y0:y1,X0:X1]=cv2.remap(src,X+dx,Y+dy,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)
def deform(im,box,fn):
    x0,y0,x1,y1=box;Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);ux=(X-x0)/(x1-x0);uy=(Y-y0)/(y1-y0);dx,dy=fn(ux,uy)
    r=im.copy();r[y0:y1,x0:x1]=cv2.remap(im,X+dx.astype(np.float32),Y+dy.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return r
def cam(fr,cx,cy,z,sx=0,sy=0):
    w,h=W/z,H/z;x=min(max(cx-w/2,0),W-w);y=min(max(cy-h/2,0),H-h)
    return cv2.warpAffine(fr,np.float32([[z,0,-x*z+sx],[0,z,-y*z+sy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def esc(fr,k): return cv2.convertScaleAbs(fr,alpha=float(k))
def tinta(fr,m): return cv2.transform(fr,np.float32(m))
def px(fr,x,y,s,c):
    x,y=int(x),int(y)
    if x<0 or y<0 or x>=W or y>=H:return
    fr[y:y+s,x:x+s]=c
def cola(fr,a,x,y,k=1.):
    h,w=a.shape[:2];x,y=int(x),int(y);X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0:return
    s=a[Y0-y:Y1-y,X0-x:X1-x];m=cv2.merge([cv2.convertScaleAbs(s[...,3],alpha=k)]*3);d=fr[Y0:Y1,X0:X1]
    fr[Y0:Y1,X0:X1]=cv2.add(cv2.multiply(s[...,:3],m,scale=1/255),cv2.multiply(d,255-m,scale=1/255))
def x4(a,k=4): return cv2.resize(a,None,fx=k,fy=k,interpolation=0)
_l={}
def legenda(fr,k,t):
    for a,b,c in V.CAPS[k]:
        if a<=t<b:
            ls=V.two(c);y=376-24*(len(ls)-1)-(2 if t-a<.07 else 0)
            for l in ls:
                if l not in _l:_l[l]=x4(V.linha(l))
                s=_l[l];cola(fr,s,(W-s.shape[1])//2,y*4);y+=24
S={}
def janela(im,box,thr=26):
    x0,y0,x1,y1=box;r=im[y0:y1,x0:x1].astype(int);m=((r[...,2]-r[...,0]>thr)&(r[...,2]>62)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((23,23),np.uint8))
    n,lb,st,_=cv2.connectedComponentsWithStats(m);o=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>2500:o[lb==i]=1
    M=np.zeros((H,W),np.uint8);M[y0:y1,x0:x1]=o
    f=im.copy();md=im[y0:y1,x0:x1]
    for _ in range(3): md=cv2.medianBlur(md,31)
    f[y0:y1,x0:x1][o>0]=md[o>0];return M,f
def chuva(fr,M,box,t,n=120,c=(120,150,255)):
    x0,y0,x1,y1=box;r=random.Random(5);h=y1-y0+80;lay=np.zeros((y1-y0,x1-x0,3),np.uint8)
    for i in range(n):
        v=r.uniform(1000,1500);x=r.uniform(0,x1-x0+120);y=(r.uniform(0,h)+t*v)%h-60;l=r.choice([24,36,48]);k=r.uniform(.35,.9)
        for q in range(0,l,6): 
            X=int((x-(y+q)*.27)//5*5);Yy=int((y+q)//6*6)
            if 0<=X<x1-x0-5 and 0<=Yy<y1-y0: lay[Yy:Yy+6,X:X+5]=tuple(int(v*k) for v in c)
    lay[M[y0:y1,x0:x1]==0]=0;fr[y0:y1,x0:x1]=cv2.max(fr[y0:y1,x0:x1],lay)
def respira(im,box,t,a,f=1.9,s=0):
    q=a*math.sin(t*f+s);return deform(im,box,lambda ux,uy:(0*ux,q*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
# ---------- 1
B1=(330,0,752,540)
def c1(t):
    if 1 not in S:
        q=L('quarto');M,f=janela(q,B1);S[1]=(M,f)
    M,f=S[1];b=respira(f,(310,740,780,1120),t,7);b=respira(b,(0,400,330,1000),t,5,1.6,1);b=respira(b,(740,370,1080,980),t,5,1.5,2.4);src=b.copy()
    chuva(b,M,B1,t)
    if 2.2<t<2.32 or 2.42<t<2.5: b[M>0]=cv2.add(b,np.full_like(b,110))[M>0];b=cv2.add(b,np.full_like(b,14))
    k=fl(t);flama(b,src,141,1015,1126,46,t,0,8);glow(b,141,1080,420,(255,140,50),.42*k-.1);glow(b,141,1070,150,(255,170,80),.35*k)
    z=1.02+.20*lp(t,0,6.4);return cam(b,540-40*lp(t,0,6),860,z)
# ---------- 2
def c2(t):
    if 2 not in S:
        a,o,n=L('reiA'),L('rei'),L('reiB')
        # noite de olhos abertos: mesma mudanca de luz que existe entre a versao acesa e a apagada
        f=lambda q:cv2.GaussianBlur(q.astype(np.float32),(0,0),22)+3
        m=np.clip(o.astype(np.float32)*np.clip(f(n)/f(a),0,2.2),0,255);
        dif=cv2.GaussianBlur(cv2.absdiff(o,a).max(2),(0,0),5);k=cv2.dilate((dif>22).astype(np.uint8),np.ones((31,31)));k=cv2.GaussianBlur(k.astype(np.float32),(0,0),8)[...,None]
        m=(m*k+n*(1-k)).astype(np.uint8);o=(o*k+a*(1-k)).astype(np.uint8)
        S[2]=(a,o,n,m)
    a,o,n,m=S[2];OY=(262,250,872,566);MY=(262,560,850,930)
    def troca(d,s,b,p,cima=False):
        x0,y0,x1,y1=b;h=int((y1-y0)*p)//6*6
        if h<=0:return
        if cima: y0=y1-h
        else: y1=y0+h
        xx=np.linspace(0,1,x1-x0);
        d[y0:y1,x0:x1]=s[y0:y1,x0:x1]
    if t<6.05:
        b=a.copy()
        if t>4.45: troca(b,o,OY,min(1,(t-4.45)/.13),True)
        if t>4.8: troca(b,o,MY,1)
    else:
        b=n.copy();troca(b,m,OY,1);
        if t<6.75: troca(b,m,MY,1)
        # palpebras descem
        if t>7.25: p=lp(t,7.25,8.35);troca(b,n,OY,p)
    b=respira(b,(120,760,960,1560),t,9 if t<6 else 0,2.2)
    if t<6.05:
        k=fl(t)*(1-.4*lp(t,5.2,6.)*(int(t*14)%2));glow(b,0,900,900,(255,130,40),.30*k-.12);b=esc(b,.86+.16*k)
    else: b=esc(b,1.0)
    z=1.0+.10*lp(t,0,4.4)+(.10*lp(t,4.45,4.8))+.04*lp(t,5,9.6)
    j=(int(t*24)%2*2-1)*3 if 4.9<t<5.95 else 0
    return cam(b,540,560,z,j,0)
# ---------- 3
B3=(360,0,722,560)
def c3(t):
    if 3 not in S:
        a,r=L('coroa'),L('racha');M,f=janela(a,B3);lu=np.zeros((H,W),np.uint8);cv2.ellipse(lu,(586,112),(54,66),0,0,360,1,-1);f[lu>0]=a[lu>0];S[3]=(M,f,r)
        S['fr']=font
    M,f,r=S[3];b=f.copy()
    pr=0 if t<6.6 else .33 if t<7.2 else .6 if t<7.7 else .8 if t<8 else 1
    if pr:
        x0,x1,y0,y1=430,650,846,1330
        if t<8: # so a linha da rachadura, sem os estilhacos
            y0,y1,x0,x1=1000,1000+int(200*pr/.8),500,566
        b[y0:y1,x0:x1]=r[y0:y1,x0:x1]
    g=t>5.2;tr=g and 5.9<t<8
    if g:
        q=3*math.sin(t*31) if tr else 0;b=deform(b,(0,240,560,1500),lambda ux,uy:(q*np.sin(np.pi*uy)*(1-ux)*1.,0*ux));b=deform(b,(520,200,1080,1500),lambda ux,uy:(-q*np.sin(np.pi*uy)*ux,0*ux))
    else: b=respira(b,(0,300,500,1100),t,5,2.);b=respira(b,(560,200,1080,1100),t,5,1.8,2)
    chuva(b,M,B3,t,90);k=fl(t);flama(b,f,75,92,266,64,t,1,12);glow(b,75,200,420,(255,130,40),.42*k-.1)
    if t<2.85: z=1.72+.12*lp(t,0,2.85);cx,cy=300,560;b=cam(b,cx,cy,z)
    elif t<5.2: z=1.72+.12*lp(t,2.85,5.2);b=cam(b,790,540,z)
    else:
        e=lp(t,5.2,5.75);z=1.55-.5*e+.09*lp(t,5.9,8.);b=cam(b,540,820,z,(int(t*30)%2*2-1)*(4 if tr else 0)+(14*math.sin(t*90)*(1-lp(t,8,8.5)) if t>=8 else 0),0)
    if 8<=t<8.13: b=cv2.add(b,np.full_like(b,int(170*(1-(t-8)/.13)+20)))
    if t>=8:
        q=t-8;R=random.Random(2)
        glow(b,540,1130,420,(255,200,90),.7*(1-lp(t,8,9.2)))
        for i in range(70):
            a=R.uniform(-3,0);v=R.uniform(200,900);x=540+v*math.cos(a)*q;y=1120+v*math.sin(a)*q+900*q*q;s=R.choice([6,6,12,12,18]);px(b,x//6*6,y//6*6,s,R.choice([(255,214,96),(255,170,50),(255,240,170)]))
    return b
# ---------- 4
FO=[(156,28),(229,160),(99,357),(104,557),(72,757),(180,975)];FA=[(830,85),(692,235),(743,420),(825,612),(824,866)]
def c4(t):
    if 4 not in S:
        d,m=L('cidade'),L('muro');r=np.random.default_rng(4)
        D=cv2.GaussianBlur(cv2.absdiff(d,m).max(2),(0,0),9);
        # caminho do muro por altura (escala 900 -> 1080)
        ys=np.array([0,120,260,340,420,520,640,760,880,1000,1110,1290])*Q;xs=np.array([570,520,440,385,420,440,415,385,330,320,345,390])*Q
        wx=np.interp(np.arange(H),ys,xs);Y,X=np.mgrid[0:H,0:W]
        bl=cv2.resize(r.uniform(0,70,(80,45)).astype(np.float32),(W,H),interpolation=0)
        thr=Y-np.abs(X-wx[:,None])*.42-bl;thr=(thr//12*12).astype(np.float32)
        S[4]=(d,m,thr,wx)
    d,m,thr,wx=S[4];n=33;p=0 if t<2.6 else int(33*min(1,((t-2.6)/5.4))**1.7+.02)/33
    ya=1600-1960*p
    if p<=0:b=d.copy()
    elif p>=1:b=m.copy()
    else:
        mk=(thr>ya).astype(np.uint8);b=np.where(mk[...,None]>0,m,d)
    src=b.copy()
    for i,(x,y) in enumerate(FO): flama(b,src,x*K,(y-34)*K,(y+22)*K,30,t,i,7)
    for i,(x,y) in enumerate(FA): flama(b,src,x*K,(y-34)*K,(y+22)*K,30,t,i+9,7)
    e=lp(t,1.4,4.);dk=.55+.45*e;b=esc(b,dk)
    for i,(x,y) in enumerate(FO): glow(b,x*K,y*K,200,(255,130,40),e*(.42*fl(t,i)-.02))
    for i,(x,y) in enumerate(FA): glow(b,x*K,y*K,200,(40,120,255),e*(.5*fl(t,i+9)-.02))
    fy=ya+30
    if 0<p<1:
        R=random.Random(int(p*33));age=(t*30%6)/6
        for q in range(26):
            yy=fy+R.uniform(-20,130)
            if 0<yy<1560: xx=wx[int(yy)]+R.uniform(-130,130);px(b,xx//6*6,(yy-30*age)//6*6,R.choice([6,12,12,18]),R.choice([(190,170,215),(140,120,175),(230,215,240)]))
        if fy>0 and fy<1500: glow(b,wx[int(fy)],fy,170,(190,170,220),.35)
    dw=lp(t,7.,9.4)
    if dw: 
        if 'ama' not in S: S['ama']=(np.linspace(1,0,H)[:,None,None]**1.3*np.ones((1,W,1))*np.array([120,62,48])).astype(np.uint8)
        b=cv2.add(b,esc(S['ama'],dw))
    j=0
    if 0<p<1: j=(int(t*30)%2*2-1)*2
    if 8<=t<8.35:j=(int(t*30)%2*2-1)*8
    z=1.42-.40*lp(t,0,8.2);return cam(b,520,900-140*lp(t,0,8),z,0,j)
# ---------- 5
def c5(t):
    if 5 not in S:
        s=L('split')
        tx=lambda s,f,z,c:x4(texto(s,f,z,c))
        S[5]=dict(s=s,ta=tx('ALDRAVA','px700',28,(255,196,84)),tn=tx('NORVÃO','px700',28,(150,204,255)),la=tx('A - I','ps',16,(255,250,235)),ln=tx('J - Z','ps',16,(255,250,235)))
        S['tag']={n:x4(texto(n,'ps',16,(150,200,255) if z else (255,196,96))) for n,z,_ in V.NM}
    s=S[5];b=s['s']
    for x0,x1,p in ((88,460,0),(622,1000,1.7)):
        b=deform(b,(x0-14,44,x1+14,520),lambda ux,uy:(12*np.sin(2.4*t+p+uy*4)*uy*np.clip(1-uy,0,.25)*4*np.sin(np.pi*ux)**.5,0*ux))
    b=respira(b,(0,560,534,1560),t,7,1.9);b=respira(b,(546,560,1080,1560),t,7,1.7,1.5)
    b=deform(b,(0,900,170,1300),lambda ux,uy:(5*np.sin(t*2)*np.sin(np.pi*ux)*np.sin(np.pi*uy),0*ux))
    o=np.zeros((H,W,3),np.uint8);o[:]=(16,8,34)
    a=lp(t,.15,.6);n=lp(t,5.05,5.5)
    if a>0:
        l=cv2.convertScaleAbs(b[:,:537],alpha=1.);w=int(537*a);o[:,:w]=l[:,537-w:]
        gl=o[:,:w];glow(o,120,760,520,(255,120,30),(.22*fl(t)-.02)*a)
    r=b[:,543:].copy();g=cv2.cvtColor(r,cv2.COLOR_RGB2GRAY);sil=cv2.merge([esc(g,.13),esc(g,.13),esc(g,.24)])
    if n<=0: o[:,543:]=sil
    else:
        w=int(537*n);o[:,543:]=sil;o[:,W-w:]=r[:,:w];glow(o,960,760,520,(40,110,255),(.26*fl(t,4)-.02)*n)
    if a>0: o[:,535:545]=(10,4,20)
    pe=np.linspace(0,1,260)[:,None,None];ps=.62*lp(t,.8,1.3);o[1160:1420]=(o[1160:1420]*(1-ps*pe)).astype(np.uint8);o[1420:]=esc(o[1420:],1-ps)
    for q,x,t0,y in (('ta',268,1.0,1226),('la',268,2.0,1346),('tn',812,6.6,1226),('ln',812,5.6,1346)):
        if t>t0: i=s[q];cola(o,i,x-i.shape[1]//2,y-int(24*(1-lp(t,t0,t0+.12))))
    for nm,z,t0 in V.NM:
        q=(t-t0)/1.25
        if 0<=q<1: 
            i=S['tag'][nm];x=540+(272 if z else -272)*ez((q-.2)/.55);y=170+950*q*q+60*q;cola(o,i,x-i.shape[1]//2,y)
        elif 1<=q<1.3: glow(o,812 if z else 268,1180,260,(70,130,255) if z else (255,150,40),1.1*(1-(q-1)/.3))
    if 5.5<t<5.62 or .6<t<.72: o=np.roll(o,8 if int(t*30)%2 else -8,0)
    return o
# ---------- 6
NA=['ANA','CAIO','BRUNO','GABI','DAVI','IGOR','ELISA','ISA','HUGO','FLAVIA'];NN=['JOÃO','LUCAS','MARIA','PEDRO','NINA','RAFA','TIAGO','SOFIA','PAULA','VITOR']
def grade():
    g=L('grade');g[600:1003,285:337]=g[600:1003,364:416];g[600:1003,741:795]=g[600:1003,362:416];m=np.zeros((H,W),np.uint8)
    for x in (352,428,503,577,652,724): cv2.line(m,(x,1075),(x+(5 if x<500 else 2 if x<560 else 0 if x<600 else -4),840),1,34)
    for a,b in ((961,1003),(896,926),(830,859)): m[a:b,285:795]=1
    m[1003:1010,290:790]=1
    sk=g[1008:1080];nz=~((sk[...,2]>165)&(sk[...,0]>95));mm=np.zeros_like(m);mm[1008:1080,288:792]=nz[:,288:792];mm=cv2.morphologyEx(mm,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));mm[1072:]=0
    m[1008:]=0;m|=mm
    A=np.dstack([g,m*255])[:, 285:795];base=A[858:1075];til=A[858:925]
    A=np.vstack([til]*12+[base]);A=cv2.resize(A,(548,A.shape[0]),interpolation=0);return A
def c6(t):
    if 6 not in S:
        p=L('porta');P=np.array([(231,1126),(707,1126),(703,900),(696,720),(676,645),(642,580),(592,520),(532,470),(470,446),(408,470),(348,520),(298,580),(264,645),(244,720),(236,900)])*np.array([K,1920/1672])
        M=np.zeros((H,W),np.uint8);cv2.fillPoly(M,[P.astype(np.int32)],255)
        ge=L('gente');G=[]
        for x0,y0,z in ((60,50,0),(60,540,0),(70,1030,0),(550,60,1),(550,530,1),(550,1030,1)):
            c=ge[y0:y0+460,x0:x0+430].copy();n,lb,st,_=cv2.connectedComponentsWithStats((c[...,3]>60).astype(np.uint8));j=1+st[1:,4].argmax();c[...,3][lb!=j]=0;c[c[...,3]<110]=0
            x,y,w,h=st[j,:4];G.append((cv2.resize(c[y:y+h,x:x+w],None,fx=.60,fy=.60,interpolation=cv2.INTER_AREA),z))
        S[6]=dict(p=p,M=M,G=G,g=grade(),tg={n:x4(texto(n,'ps',8,(150,200,255) if z else (255,196,96),ob=1)) for z,l in enumerate((NA,NN)) for n in l})
    s=S[6];b=s['p'].copy();src=s['p']
    q=min(1,max(0,(t-1.2)/4.4));st=math.floor(q*9+1e-6)/9;st=min(1,st+(1/9)*min(1,((q*9)%1)*4)) if q<1 else 1
    bot=int(700+590*st);g=s['g'];y0=bot-g.shape[0];lay=np.zeros((H,W,4),np.uint8);a0=max(0,y0);lay[a0:bot,266:814]=g[a0-y0:];lay[...,3]=cv2.min(lay[...,3],s['M'])
    sh=np.roll(lay[...,3],(10,8),(0,1));sh=cv2.min(sh,s['M']);b[sh>0]=(b[sh>0]*.55).astype(np.uint8);b[lay[...,3]>0]=lay[...,:3][lay[...,3]>0]
    for x,sd in ((104,0),(979,3)): flama(b,src,x,752,892,56,t,sd,11)
    glow(b,104,840,420,(255,130,40),.45*fl(t)-.1);glow(b,979,840,420,(40,120,255),.55*fl(t,3)-.1)
    R=random.Random(8)
    for i in range(20):
        z=i%2;j=i//2;t0=-1.3+j*.78+z*.36;d=(t-t0)*430
        if d<-10 or d>820 or t0>4.9: continue
        im,_=s['G'][(j%3)+3*z];ph=t*13+i*1.3;up=abs(math.sin(ph));an=5*math.sin(ph);h,w=im.shape[:2]
        x=540+(d if z else -d);yb=1392+(j%2)*26
        Mx=cv2.getRotationMatrix2D((w/2,h/2),an,1);Mx[:,2]+=20;im=cv2.warpAffine(im,Mx,(w+40,h+40),flags=cv2.INTER_NEAREST)
        so=np.zeros((20,170,4),np.uint8);so[...,3]=0;cv2.ellipse(so,(85,10),(80,9),0,0,360,(10,4,24,130),-1);
        ap=min(1,max(0,(d+10)/70));cola(b,so,x-85,yb-12,ap);cola(b,im,x-w/2-20,yb-h-20-16*up,ap)
        for q2 in range(3): px(b,(x-(1 if z else -1)*(70+q2*22+R.uniform(0,12)))//6*6,(yb-8-q2*6-10*up)//6*6,12-q2*3,(196,160,190)) if d>40 else None
        tg=s['tg'][(NN if z else NA)[j%10]];cola(b,tg,x-tg.shape[1]//2,yb-h-64-16*up,ap)
    j=0
    if t>5.6:
        q=t-5.6;j=16*math.sin(q*70)*max(0,1-q/.4);R=random.Random(1)
        for i in range(44): x=R.uniform(270,810)+R.uniform(-160,160)*q;y=1296+R.uniform(-20,40)-R.uniform(10,150)*q**.6;(px(b,x//6*6,y//6*6,R.choice([6,12,18]),(188,168,205)) if q<R.uniform(.4,1.1) else None)
    return cam(b,540,1000,1.0+.06*lp(t,0,6.5)+.012,0,j)
# ---------- 7
def c7(t):
    if t>V.__dict__.get('BLK',5.35): return np.zeros((H,W,3),np.uint8)
    if 7 not in S:
        s=L('trono');P=(np.array([(268,940),(628,940),(708,1068),(192,1068)])*Q).astype(np.int32);M=np.zeros((H,W),np.uint8);cv2.fillPoly(M,[P],255)
        g=cv2.cvtColor(s,cv2.COLOR_RGB2GRAY);cr=((g<62)&(M>0)).astype(np.uint8);cr[:1138]=0;cr[1268:]=0;cr[:,:470]=0;cr[:,612:]=0
        n,lb,st,_=cv2.connectedComponentsWithStats(cr);j=1+st[1:,4].argmax();cr=(lb==j).astype(np.uint8)*255
        ha=cv2.GaussianBlur(cv2.dilate(cr,np.ones((9,9))),(0,0),26);S[7]=(s,M,cr,ha)
    s,M,cr,ha=S[7];b=s.copy();i=[k for k in V.KN if t>=k];n=len(i);q=t-i[-1] if i else 9
    lf=int([10,18,30][n-1]*(1-q/.24)) if i and q<.24 else 0
    gk=(.45+.35*n)*max(0,1-q/.75) if i else 0;gk+=.18*n*(.7+.3*math.sin(t*5)) if i else 0
    if gk:
        c=cv2.convertScaleAbs(cr,alpha=min(1,gk));b=cv2.add(b,cv2.merge([esc(c,.75),esc(c,.25),c]))
        h=cv2.convertScaleAbs(ha,alpha=1.7*gk);b=cv2.add(b,cv2.merge([esc(h,.7),esc(h,.15),h]))
    if lf:
        k=b.copy();b[M>0]=(20,6,40);ys,xs=np.nonzero(M);yy=ys-lf;b[yy,xs]=k[ys,xs]
    # luar tremula, poeira
    for x in (250,830): glow(b,x,760,420,(60,90,220),.10+.05*math.sin(t*1.7+x))
    R=random.Random(6)
    for j in range(46):
        x=R.uniform(180,900)+18*math.sin(t*.8+j);y=(R.uniform(0,900)+t*28)%900+330;k=int(90+80*math.sin(t*2+j));px(b,x//5*5,y//5*5,5,(k+30,k+50,min(255,k+110)))
    if i and q<.95:
        for j in range(30+26*n): vx,vy=R.uniform(-420,420),R.uniform(-520,-90);px(b,(540+vx*.55+vx*q)//6*6,(1210+R.uniform(-60,55)+vy*q+900*q*q)//6*6,R.choice([6,6,12]),(178,164,210))
        for j in range(16*n): px(b,R.uniform(0,W)//6*6,(R.uniform(0,500)+q*q*1500)//6*6,R.choice([6,12]),(120,108,160))
    sh=([10,16,28][n-1]*math.sin(q*75)*max(0,1-q/.4)) if i else 0
    z=1.0+.28*lp(t,0,3)+.12*lp(t,3.4,5.3);return cam(b,540,1010*lp(t,0,3)+760*(1-lp(t,0,3)),z+.02,sh*.6,sh)
F={1:c1,2:c2,3:c3,4:c4,5:c5,6:c6,7:c7}
FD={1:(0,0),2:(.2,.5),3:(.2,.3),4:(.3,.3),5:(0,.2),6:(.2,.25),7:(.6,0)}
def quadro(k,t):
    fr=F[k](t)
    fr=np.ascontiguousarray(fr).copy()
    d=C[k][0];fi,fo=FD[k];z=1
    if fi and t<fi:z=t/fi
    if fo and t>d-fo:z=max(0,(d-t)/fo)
    if z<1: fr=esc(fr,z)
    legenda(fr,k,t);return fr
if __name__=='__main__':
    k=int(sys.argv[1]);n=round(C[k][0]*FPS);o=f'v2/c{k}.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',o],stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(quadro(k,i/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0: os.rename(o,f'v2/c{k}.mp4');print(k,n)
