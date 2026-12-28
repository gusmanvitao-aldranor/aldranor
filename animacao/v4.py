import v3
from v3 import *
ORD=[1,2,3,4,24,25,26,5,27,7,29]
FK={k:k for k in ORD};FK[1]=21
D=v3.D;D.update({4:3.9,24:7.5,25:6.0,26:4.2,27:6.1,29:6.5})
VO.update({24:[(.25,0,9)],25:[(.25,0,9)],26:[(.25,0,9)],27:[(.35,0,9)],29:[(.3,0,9)]})
J['1']=J['21']
TX.clear();TX.update({1:[(0,'Este reino tem zero seguidores.'),(1.9,'E existe um motivo'),(3.06,'pra ele estar vazio.')],
24:[(0,'Os dois lados'),(.7,'entraram em guerra.'),(1.98,'Casa por casa,'),(2.86,'as luzes se apagaram.'),(4.32,'Até não sobrar'),(5.18,'quase ninguém.')],
25:[(0,'Sobraram só seis pessoas.'),(1.62,'De um lado, Íria,'),(2.36,'com Bento e Dália.'),(3.5,'Do outro, Noro,'),(4.34,'com Tito e Runa.')],
26:[(0,'Mas seis pessoas'),(.82,'não levantam um reino.'),(2.38,'É aí que você entra.')],
27:[(0,'Pra cada novo seguidor,'),(1.32,'uma luz se acende.'),(2.5,'Mais casas,'),(3.52,'mais muralhas,'),(4.26,'mais soldados.')],
29:[(0,'Segue a página'),(.68,'e comenta o seu nome.'),(2.24,'No próximo episódio,'),(3.56,'os primeiros chegam ao portão.')]})
v3.DEST+=('vazio','motivo','apagaram','seis','ninguém','você','luz','acende','primeiros','Bento','Dália')
COR.update({'Bento':(255,176,72),'Dália':(255,176,72),'Tito':(128,186,255),'Runa':(128,186,255)})
for k,l in TX.items():
    Lc=[]
    for i,(a,tx) in enumerate(l):
        t0=real(k,a);e=J[str(k)]['d'];Lc.append((t0,real(k,l[i+1][0]) if i+1<len(l) else VO[k][0][0]+e+.3,tx))
    CP[k]=Lc
v3.G=.3+3.64
def cel():
    if 'cel' not in S: s6(1.0)
    return S['cel'],S['esc']
# chama solta, recortada da tocha da arte
def fogo():
    if 'fogo' not in S:
        a=L_('coroa')[95:272,18:128].copy();r,g,b=[a[...,i].astype(int) for i in range(3)];m=((r>150)&(r>b+70)).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats(m);j=1+st[1:,4].argmax();a[lb!=j]=0;S['fogo']=np.pad(a,((20,0),(24,24),(0,0)))
    return S['fogo']
FG=[(230,640,1.3),(330,790,1.7),(560,500,1.2),(860,620,1.4),(740,780,1.8),(120,470,1.1),(930,980,1.5),(110,1110,1.6),(640,900,1.3),(420,300,1.1),(960,380,1.2),(700,1200,1.4)]
def fogueira(b,x,y,z,t,i,k):
    f=fogo();o=f.copy();h,w=f.shape[:2];flama(o,f,w//2,0,h,w//2,t,i*1.7,12);z*=k
    if z<.15:return
    o=cv2.resize(o,None,fx=z,fy=z*(1+.12*math.sin(t*11+i)),interpolation=0);h,w=o.shape[:2];X,Y=int(x-w/2),int(y-h);a,c,d_,e=max(0,X),max(0,Y),min(W,X+w),min(H,Y+h)
    if d_>a and e>c:
        sr=o[c-Y:e-Y,a-X:d_-X];mm=sr.max(2)>60;b[c:e,a:d_][mm]=sr[mm]
    glow(b,x,y-h*.3,int(170*z)//8*8+8,(255,110,30),.55*fl(t,i)*k)
def flecha(b,x0,y0,x1,y1,q,c):
    if not 0<q<1:return
    P=lambda q:(x0+(x1-x0)*q,y0+(y1-y0)*q-260*4*q*(1-q))
    a,d=P(q),P(max(0,q-.07));a=(int(a[0]),int(a[1]));d=(int(d[0]),int(d[1]))
    cv2.line(b,d,a,(20,10,24),16);cv2.line(b,d,a,(196,160,120),7);glow(b,a[0],a[1],56,c,1.1);px(b,a[0]-9,a[1]-9,18,(255,240,190))
def dest(t,m):
    """cidade em guerra; m = quanto ja apagou (0 a 1)"""
    c,es=cel();s=L_('muro');b=s.copy();tochas(b,s,t,1.);return b,es,c
def s24(t):
    c,es=cel();s=L_('muro');b=s.copy();tochas(b,s,t,.8)
    k=lp(t,.6,1.3);off=max(0,min(1,(t-2.1)/3.2));b=cv2.addWeighted(b,1,np.full_like(b,(40,0,0)),.8*k,0)
    for i,(x,y,z) in enumerate(FG): fogueira(b,x,y,z,t,i,lp(t,.7+.11*i,1.1+.11*i))
    b0=es.copy()
    if off>0:
        lim=1.02-1.05*off**.9;mk=(c<lim)[...,None];nv=(c>=lim)&(c<lim+.05);o=np.where(mk,b,b0)
        o[nv]=(b[nv]*.45).astype(np.uint8)
    else:o=b
    # brasas que sobram onde havia fogo
    for i,(x,y,z) in enumerate(FG):
        if off>0 and c[min(y,H-1),x]>=1.02-1.05*off**.9: glow(o,x,y-20,60,(255,80,20),.45*fl(t,i)*(1-.8*lp(t,5,7.2)))
    R=random.Random(3)
    for i in range(34):
        t0=.35+i*.105;L_r=i%2;x0,x1=(R.uniform(60,430),R.uniform(620,1020));
        if L_r:x0,x1=x1,x0
        y0,y1=R.uniform(420,1300),R.uniform(420,1300);flecha(o,x0,y0,x1,y1,(t-t0)/.62,(60,140,255) if L_r else (255,140,50))
    for i in range(60):
        v=R.uniform(60,160);x=R.uniform(0,W)+20*math.sin(t*2+i);y=(R.uniform(0,1700)-t*v)%1700
        if k: px(o,x//6*6,y//6*6,6,tuple(int(q*k*(1-.7*off)) for q in (255,150,60)))
    j=(9*math.sin(t*63)*k*(1-off))
    o=cam(o,540,760,1.0+.10*lp(t,0,3)+.10*lp(t,3,7.4)+.02,j*.6,j)
    return o
def bon(i,flip=False,z=1.):
    q=('bon',i,flip,z)
    if q not in S:
        if 6 not in S:c6(1.0)
        im=S[6]['G'][i][0];
        im=cv2.resize(im,None,fx=z,fy=z,interpolation=0);S[q]=im[:,::-1].copy() if flip else im
    return S[q]
def lider(n,h):
    q=('lid',n,h)
    if q not in S:
        a=L(n);r=cv2.boundingRect((a[...,3]>100).astype(np.uint8));a=a[r[1]:r[1]+r[3],r[0]:r[0]+r[2]].copy();a[...,3]=np.where(a[...,3]>140,255,0);S[q]=cv2.resize(a,(int(r[2]*h/r[3]),h),interpolation=cv2.INTER_AREA)
    return S[q]
def som_(b,x,y,w):
    s=np.zeros((60,int(w),4),np.uint8);cv2.ellipse(s,(int(w)//2,30),(int(w)//2-4,24),0,0,360,(6,2,18,150),-1);cola(b,s,x-w/2,y-34)
def pe(b,im,x,y,nm,c,t,s=0,a=1.,tz=12,anda=0.):
    h,w=im.shape[:2];up=abs(math.sin(t*12+s))*14*anda;br=int(4*math.sin(t*2.4+s))
    im2=cv2.resize(im,(w,h+br),interpolation=0) if not anda else im;h=im2.shape[0]
    som_(b,x,y,w*.8);cola(b,im2,x-w/2,y-h-up,a);g=tt(nm,'px700',24,c,2,3 if tz>8 else 2);cola(b,g,x-g.shape[1]//2,y-h-up-g.shape[0]-10,a)
def fundo(t,cor,k=.42):
    s=L_('porta');b=s.copy();[flama(b,s,x,752,892,56,t,sd,11) for x,sd in ((104,0),(979,3))];b=esc(b,k)
    for x,c in ((104,(255,130,40)),(979,(40,120,255))): glow(b,x,840,380,c,.4*fl(t,x))
    if cor: glow(b,540,900,900,cor,.45)
    return b
def s25(t):
    a,c=1.75,3.6
    if t<a:
        ce,es=cel();b=es.copy()
        for i,(x,y) in enumerate(((330,760),(250,880),(410,900),(760,760),(680,900),(850,880))):
            q=lp(t,.15+.12*i,.35+.12*i);cc=(255,150,50) if i<3 else (60,140,255);glow(b,x,y,150,cc,.8*q*fl(t,i));px(b,x-12,y-12,24,tuple(int(v*q) for v in ((255,236,180) if i<3 else (200,232,255))))
        b=cam(b,540,820,1.05+.08*t,0,0);cen(b,tt('SOBRARAM','px700',28,CL),540,215);cen(b,tt('6','px700',80,(255,220,120),3),540,310-(20 if t<.12 else 0));return b
    if t<c:
        q=t-a;b=fundo(t,(150,60,10));m=ez(q/.45);e=1-ez(q/.75)
        pe(b,bon(0,True,1.6),205-420*e,1400,'BENTO',OR,t,0,1,10,1 if e>.02 else 0);pe(b,bon(2,False,1.6) if 0 else bon(1,False,1.6),880+420*e,1400,'DÁLIA',OR,t,2,1,10,1 if e>.02 else 0)
        pe(b,lider('iria',900),540,1420+int(60*(1-m)),'ÍRIA',OR,t,1,m,12);return cam(b,540,960,1.03+.05*q)
    q=t-c;b=fundo(t,(10,50,160));m=ez(q/.45);e=1-ez(q/.75)
    pe(b,bon(4,False,1.6),200-420*e,1400,'TITO',AZ,t,0,1,10,1 if e>.02 else 0);pe(b,bon(5,True,1.6),885+420*e,1400,'RUNA',AZ,t,2,1,10,1 if e>.02 else 0)
    pe(b,lider('noro',900),540,1420+int(60*(1-m)),'NORO',AZ,t,1,m,12);return cam(b,540,960,1.03+.05*q)
def s26(t):
    b=fundo(t,None,.45);e=lp(t,2.45,2.7)
    pe(b,lider('iria',600),285-30*e,1250,'ÍRIA',OR,t,1,1,10);pe(b,lider('noro',600),795+30*e,1250,'NORO',AZ,t,2,1,10)
    if t>2.5:
        q=ez((t-2.55)/.3);g=bon(2,True,1.5).copy();s=g[...,3]>0;g[s,:3]=(g[s,:3]*.12+np.array((255,214,110))*.88).astype(np.uint8);yy=1270-int(500*(1-q))
        glow(b,540,1080,460,(255,190,80),.75*e+.15*math.sin(t*6));cola(b,g,540-g.shape[1]//2,yy-g.shape[0]);h=tt('VOCÊ','px700',34,(255,220,120),2,4);cen(b,h,540,yy-g.shape[0]-150)
    for x,im,n,c,s_ in ((150,bon(0,True,.92),'BENTO',OR,0),(408,bon(1,True,.92),'DÁLIA',OR,1),(672,bon(4,True,.92),'TITO',AZ,2),(930,bon(5,True,.92),'RUNA',AZ,3)):
        pe(b,im,x+(-24 if x<540 else 24)*e,1385,n,c,t,s_,1,8)
    if 2.8<t<2.95:b=cv2.add(b,np.full_like(b,40))
    j=12*math.sin(t*70)*max(0,1-(t-2.85)/.3) if t>2.85 else 0
    return cam(b,540,1050,1.01+.03*lp(t,0,2.4),0,j)
def s27(t):
    # reaproveita o crescimento com novos tempos: muralhas em 3.87, soldados em 4.61
    tm,ts=3.87,4.61
    if t>=ts:return s6(6.65+(t-ts))
    if t>=tm:return s6(5.87+min(.77,t-tm))
    return s6(mp(t,[(0,1.7),(.6,2.2),(3.87,5.8)]))
def s29(t):
    b=c6(t);g=tt('COMENTE O','px700',30,CL,3);h=tt('SEU NOME','px700',44,(255,220,120),3);a=lp(t,.9,1.05)
    if a>0: b[:560]=(b[:560]*(1-(.55*a)*np.linspace(1,0,560)[:,None,None])).astype(np.uint8);cen(b,g,540,210-int(20*(1-a)),a);cen(b,h,540,325-int(20*(1-a)),a)
    return b if t<6.2 else esc(b,max(0,1-(t-6.2)/.2))
SF.update({24:s24,25:s25,26:s26,27:s27,29:s29})
if __name__=='__main__':
    k=int(sys.argv[1]);n=round(D[k]*FPS);o=f'v4/c{k}.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',o],stdin=subprocess.PIPE)
    for i in range(n):p.stdin.write(q3(k,i/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0:os.rename(o,f'v4/c{k}.mp4');print(k,n)
