from arte import *
import json,sys,subprocess,os
FPS=30
D=json.load(open('/home/claude/voz/dur.json'))
O=(255,150,60);Z=(90,150,255);LU=(110,130,220)
def n1(c): return np.array(c,np.float32)/255
WARM=(1.0,.62,.3);BLUE=(.35,.6,1.15);MOON=(.42,.5,.95)
# cena: dur, [(inicio, chave, texto)]
C={1:(6.4,[(.7,'n_1_1','O rei tinha dois filhos,| uma coroa...'),(4.0,'n_1_2','e um último suspiro.')]),
2:(9.6,[(.7,'n_2_1','Ele juntou o ar que restava| pra dizer uma última palavra.'),(7.0,'n_2_2','E morreu no meio dela.')]),
3:(9.8,[(.7,'n_3_1','Íria jura que ouviu o nome dela.'),(3.1,'n_3_2','Noro jura que ouviu o dele.'),(5.4,'n_3_3','E nenhum dos dois soltou a coroa.')]),
4:(9.6,[(.6,'n_4_1','Naquela noite,| o povo escolheu em quem acreditar.'),(4.9,'n_4_2','Antes do sol nascer,| já tinha um muro no meio da cidade.')]),
5:(13.4,[(.7,'n_5_1','Se o seu nome começa de A até I,| você é de Aldrava.'),(5.3,'n_5_2','De J até Z,| você é de Norvão.'),(9.1,'n_5_3','Você não escolhe o lado.'),(11.0,'n_5_4','O seu nome escolhe.')]),
6:(6.8,[(.5,'n_6_1','Comenta o seu nome.'),(2.5,'n_6_2','No próximo episódio,| o portão fecha.')]),
7:(6.6,[])}
def ez(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def lp(t,a,b): return ez((t-a)/(b-a))
def fl(t,s=0): k=int(t*10)+s*31; return .9+.1*math.sin(k*1.7)+.05*math.sin(k*4.1)
# ---- legendas
def cap_chunks(txt): return [q.strip() for q in txt.split('|')]
def two(t):
    if len(t)<=20: return [t]
    ws=t.split();b=min(range(1,len(ws)),key=lambda i:abs(len(' '.join(ws[:i]))-len(' '.join(ws[i:]))));return [' '.join(ws[:b]),' '.join(ws[b:])]
CAPS={}
for k,(d,ls) in C.items():
    L=[]
    for st,key,tx in ls:
        ch=cap_chunks(tx);tot=sum(len(c) for c in ch);t=st
        for i,c in enumerate(ch):
            dt=D[key]*len(c)/tot; L.append((t,t+dt+(.35 if i==len(ch)-1 else 0),c)); t+=dt
    CAPS[k]=L
_cc={}
def linha(l):
    if l in _cc: return _cc[l]
    f=font('px500',22);ps=[]
    parts=[];
    for w in l.split(): 
        c=(255,250,235)
        if 'Aldrava' in w or 'Íria' in w: c=(255,176,72)
        if 'Norvão' in w or 'Noro' in w: c=(128,186,255)
        parts.append((w,c))
    sp=6;wd=sum(int(f.getlength(w)) for w,_ in parts)+sp*(len(parts)-1)
    a=np.zeros((34,wd+10,4),np.uint8);x=5;m_all=np.zeros(a.shape[:2],bool);cols=[]
    for w,c in parts:
        im=Image.new('1',(a.shape[1],34));d=ImageDraw.Draw(im);d.fontmode='1';
        if w[0]=='Z': 
            y0=f.getbbox('T',anchor='la')[1]+3;h=f.getbbox('T')[3]-f.getbbox('T')[1];d.rectangle((x+1,y0,x+11,y0+1),fill=1);d.rectangle((x+1,y0+h-2,x+11,y0+h-1),fill=1)
            for q in range(h-2): X=x+10-round(9*q/(h-3));d.rectangle((X-1,y0+1+q,X+1,y0+1+q),fill=1)
            d.text((x+int(f.getlength('Z')),3),w[1:],fill=1,font=f)
        else: d.text((x,3),w,fill=1,font=f)
        m=np.array(im);cols.append((m,c));m_all|=m;x+=int(f.getlength(w))+sp
    q=m_all.copy()
    for dx in range(-2,3):
        for dy in range(-2,4): q|=shift(m_all,dx,dy)
    a[q]=(14,8,22,255)
    for m,c in cols:a[m]=(*c,255)
    _cc[l]=a;return a
def legenda(fr,k,t):
    for a,b,c in CAPS[k]:
        if a<=t<b:
            ls=two(c);y=376-24*(len(ls)-1)-(2 if t-a<.07 else 0)
            for l in ls: s=linha(l);paste(fr,s,(W-s.shape[1])//2,y);y+=24
def glow(fr,x,y,r,c,k=1.):
    x,y,r=int(x),int(y),int(r);X0,Y0,X1,Y1=max(0,x-r),max(0,y-r),min(fr.shape[1],x+r),min(fr.shape[0],y+r)
    if X1<=X0 or Y1<=Y0:return
    Y,X=np.mgrid[Y0:Y1,X0:X1];f=np.clip(1-np.hypot(X-x,Y-y)/r,0,1)**1.6*k
    f=np.floor(f*5+B[Y%4,X%4])/5
    fr[Y0:Y1,X0:X1]=np.clip(fr[Y0:Y1,X0:X1]+f[...,None]*np.array(c),0,255).astype(np.uint8)
def chama(fr,x,y,t,s=1,az=False,sd=0):
    k=int(t*10)+sd;h=[9,11,10,12,8,11][k%6]*s;dx=[0,1,0,-1,1,0][k%6]
    a,b,c=((255,110,40),(255,190,70),(255,248,200)) if not az else ((40,100,240),(110,180,255),(235,248,255))
    im=Image.fromarray(fr);d=ImageDraw.Draw(im)
    for q,cc in ((1,a),(.68,b),(.36,c)):
        d.polygon([(x-3.2*s*q,y-2*s*q),(x-1.5*s*q,y),(x+1.5*s*q,y),(x+3.2*s*q,y-2*s*q),(x+1.8*s*q,y-h*.55*q),(x+dx*s,y-h*q),(x-2*s*q,y-h*.5*q)],fill=cc)
    fr[:]=np.array(im)
def pedra(c,x0,y0,x1,y1,bw,bh,base,seed=1,**k):
    r=random.Random(seed);j=0;y=y0
    while y<y1:
        x=x0-(bw//2 if j%2 else 0)
        while x<x1:
            a,b=max(x0,x),min(x1,x+bw)
            if b-a>2: c.rect(a,y,b-1,min(y1,y+bh)-1,mul(hx(base),r.uniform(.86,1.12)),d=1,hl=1.14,sh=.86,ed=.62)
            x+=bw
        y+=bh;j+=1
# ================= CENA 1
def mk1():
    c=Cv(W,640);c.flat(0,0,W,640,'#2c2338');pedra(c,0,0,W,430,30,15,'#4a3d5c',3)
    c.rect(0,425,W,640,'#4a2f2a',hl=1,sh=1)
    for y in (446,470,498,530,566): c.line([(0,y),(W,y)],'#2f1c1d',1)
    for i,x in enumerate(range(-20,300,37)): c.line([(135+(x-135)*.8,428),(135+(x-135)*1.5,640)],'#3a2422',1)
    # janela
    c.rr(86,38,184,214,48,'#6d6480',d=3); 
    win=c.rr(94,46,176,206,40,'#1b2450',hl=1,sh=1);
    c.ell(140,66,164,90,'#dfe6ff',clip=win,hl=1,sh=.86,ed=0);c.flat(133,46,137,206,'#6d6480')
    for y in (96,150): c.flat(94,y,176,y+3,'#6d6480')
    c.rect(78,206,192,214,'#7d7392')
    for sx in (0,1):
        p=[(62,28),(98,28),(94,120),(80,218),(58,222)];p=[(270-x,y) for x,y in p] if sx else p
        c.poly(p,'#7a2338',d=4)
        for k in (70,78,86): x=270-k if sx else k; c.line([(x,36),(x+(3 if sx else -3),212)],'#541627',1)
    c.rect(52,24,218,30,'#c08a35')
    # cama
    c.rr(66,238,204,360,14,'#6b3f26',d=3);c.rr(76,248,194,350,9,'#8a5431',d=3);c.ell(58,228,74,244,'#d9a441');c.ell(196,228,212,244,'#d9a441')
    c.poly([(126,236),(130,226),(135,232),(140,226),(144,236),(143,246),(127,246)],'#e8b23f')
    c.poly([(78,320),(192,320),(212,470),(58,470)],'#8e2436',d=5);c.poly([(76,322),(194,322),(197,344),(73,344)],'#e6dff0',d=3)
    for x0,x1 in ((100,88),(135,135),(170,182)): c.line([(x0,346),(x1,468)],'#6a1626',2)
    c.poly([(58,460),(212,460),(214,474),(56,474)],'#d9a441')
    paste(c.a,rei_deitado(),100,272)
    # pes e mesa
    paste(c.a,iria(1,look=1,mood='triste'),0,350);paste(c.a,noro(1,look=-1,mood='triste'),186,350)
    c.rr(92,470,178,484,3,'#7a4a2c',d=2);c.rect(100,484,108,560,'#5b351f');c.rect(162,484,170,560,'#5b351f')
    paste(c.a,coroa(1),126,440)
    c.rect(106,452,114,470,'#f1e6cc',d=2);c.rr(101,467,119,472,2,'#c08a35');c.flat(109.5,449,110.5,452,'#2a1a14')
    return c.a[...,:3].copy(),win
def cena1(t):
    if 1 not in S: S[1]=mk1()
    bg,win=S[1];off=int(50+84*lp(t,.2,3.6))
    k=fl(t)
    fr=light(bg,[(110,446,190,WARM,1.45*k),(135,120,260,MOON,.8)],(.22,.2,.34))
    # chuva na janela
    r=random.Random(5);im=Image.fromarray(fr);d=ImageDraw.Draw(im)
    for i in range(46):
        x=r.uniform(94,176);y=(r.uniform(0,170)+t*330*r.uniform(.8,1.2))%170+42;d.line([(x,y),(x-2,y+7)],fill=(118,140,214))
    n=np.array(im);w=win&(np.abs(np.arange(W)-135)>2)[None,:]
    w[96:100]=False;w[150:154]=False;fr[w]=n[w]
    if int(t*30) in range(66,69): fr[w]=np.clip(fr[w].astype(int)+120,0,255)
    glow(fr,110,444,34,(120,64,16),k);chama(fr,110,452,t)
    return fr[off:off+H].copy()
# ================= CENA 2
_rk={}
def rk(l,lx,m):
    q=(round(l*12)/12,lx,round(m*8)/8)
    if q not in _rk:_rk[q]=rei_close(q[0],q[1],q[2])
    return _rk[q]
def cena2(t):
    if 2 not in S:
        c=Cv(W,H);c.flat(0,0,W,H,'#3a2418')
        for x in range(0,W,34): c.rect(x,0,x+33,H,'#5e3822',d=2)
        c.rr(-10,-20,280,36,10,'#7a4a2c',d=4);c.poly([(0,290),(270,290),(270,480),(0,480)],'#e0d8ec',d=5);c.poly([(0,350),(60,338),(135,346),(210,338),(270,350),(270,480),(0,480)],'#8e2436',d=5);c.poly([(0,344),(60,332),(135,340),(210,332),(270,344),(270,354),(210,342),(135,350),(60,342),(0,354)],'#d9a441')
        S[2]=c.a[...,:3].copy()
    lid=.36+.05*math.sin(t*2)
    if t>4.45: lid=lid+(1.05-lid)*lp(t,4.45,4.65)
    if 1.9<t<2.05 or 3.1<t<3.25: lid=.05
    lk=(0,0) if t<4.9 else (0,2) if t<5.0 else (0,5)
    m=0 if t<4.7 else .85*lp(t,4.7,5.1)
    if t>6.1: m=.85-.45*lp(t,6.3,7.2); lid=1.05-1.05*lp(t,7.3,8.3)
    out=t>6.05
    y=62+(0 if out else int(round(1.2*math.sin(t*2.4))))
    b=S[2].copy();paste(b,rk(lid,lk,m),20,y)
    # vela em primeiro plano
    v=Cv(40,120);v.rect(12,24,28,96,'#f1e6cc',d=3);v.poly([(12,24),(16,20),(24,22),(28,30),(26,40),(20,30),(14,34)],'#fffbee');v.rr(2,92,38,104,4,'#c08a35',d=2);v.flat(19,16,20.4,22,'#2a1a14');v.outline();paste(b,v.a,4,250)
    k=fl(t)*(1-.35*lp(t,5.2,6.0)*(int(t*12)%2))
    if out: fr=light(b,[(235,60,300,MOON,.55)],(.13,.13,.27))
    else: fr=light(b,[(26,255,290,WARM,1.35*k),(250,40,240,MOON,.4)],(.16,.13,.24))
    if not out: glow(fr,24,262,46,(130,70,20),k);chama(fr,24,270,t,1.7)
    else:
        for i in range(7):
            q=(t-6.05)*(12+i)-i*3
            if 0<q<70: x=int(24+4*math.sin(q*.12+i));yy=int(264-q);z=max(0,1-q/70);fr[yy:yy+2,x:x+2]=(fr[yy:yy+2,x:x+2]*(1-.5*z)+np.array((150,150,190))*.5*z).astype(np.uint8)
    return fr
# ================= CENA 3
def cena3(t):
    if 3 not in S:
        c=Cv(W,H);pedra(c,0,0,W,H,38,19,'#4a4058',8)
        c.rr(105,60,165,230,30,'#6d6480',d=3);c.rr(111,66,159,224,24,'#1b2450',hl=1,sh=1);c.flat(133,66,137,224,'#6d6480');c.flat(111,140,159,143,'#6d6480')
        T=Cv(W,190);T.poly([(0,12),(270,12),(270,190),(0,190)],'#7a2338',d=4);T.rect(-4,2,274,16,'#a5324a',d=3);T.rect(-4,18,274,22,'#d9a441',d=1)
        for x in range(12,270,28): T.line([(x,24),(x-3,190)],'#541627',2)
        A=T.a;A[...,3]=255;A[:2,:,3]=0
        S[3]=dict(bg=c.a[...,:3].copy(),T=A,i0=iria(2,look=0),i1=iria(2,look=2,arm=(56,64)),n0=noro(2,look=0),n1=noro(2,look=-2,arm=(8,64)),k=[coroa(2,x) for x in (0,.3,.6,1)],h=coroa_metades(2),ib=iria(2,blink=True),nb=noro(2,blink=True))
    s=S[3];b=s['bg'].copy();a=lp(t,.3,1.1);n=lp(t,2.8,3.6);g=t>5.2
    j=(int(t*14)%2)*2-1 if g and 5.9<t<8.0 else 0
    sep=0 if t<8.0 else int(9*lp(t,8.0,8.2))
    iy=122+int(70*(1-a));ny=122+int(70*(1-n))
    cx,cy=91+j,222+(0 if g else 10)
    if sep: 
        paste(b,s['h'][0],cx-sep,cy+1);paste(b,s['h'][1],cx+sep,cy-1)
    else: paste(b,s['k'][0 if t<6.6 else 1 if t<7.2 else 2 if t<7.7 else 3],cx,cy)
    if a>0: paste(b,s['i1'] if g else s['ib'] if 2.2<t<2.33 else s['i0'],-44+j-sep,iy)
    if n>0: paste(b,s['n1'] if g else s['nb'] if 4.5<t<4.63 else s['n0'],146+j+sep,ny)
    paste(b,s['T'],0,292)
    f=fl(t)
    fr=light(b,[(10,190,185,WARM,1.45*a*f),(260,190,185,BLUE,1.35*n*f),(135,245,70,(1,.9,.6),.8)],(.15,.13,.23))
    if 8.0<=t<8.12: fr=np.clip(fr.astype(int)+130,0,255).astype(np.uint8)
    if t>8.0:
        r=random.Random(2)
        for i in range(26):
            vx,vy=r.uniform(-60,60),r.uniform(-110,-20);q=t-8.0;x=int(135+vx*q);y=int(255+vy*q+130*q*q)
            if y<292 and 1<x<W-2: fr[y:y+2,x:x+2]=(255,214,110)
    return fr
# ================= CENA 4
def casa(c,x,y,w,r,clip=None):
    rf=r.choice(['#7a4038','#6a4a5a','#81543a','#5a4a68']);wl=r.choice(['#a58c74','#94806f','#8a7a80'])
    h=r.randint(11,14);rh=r.randint(12,16)
    c.rect(x,y-h,x+w,y,wl,d=1,clip=clip);c.poly([(x-3,y-h),(x+4,y-h-rh),(x+w-4,y-h-rh),(x+w+3,y-h)],rf,d=2,clip=clip)
    for yy in range(y-h-rh+4,y-h,4): c.line([(x,yy),(x+w,yy)],mul(hx(rf),.74),1) if clip is None else None
    c.rect(x+w//2-2,y-8,x+w//2+2,y,'#3a241c',hl=1,sh=1,clip=clip)
    return [(x+5,y-8),(x+w-7,y-8)]
def mk4():
    r=random.Random(12);c=Cv(W,H);c.flat(0,0,W,H,'#4b4a45')
    for i in range(900): x,y=r.randint(0,W),r.randint(0,H);c.a[min(y,H-1),min(x,W-1),:3]=r.choice([(88,86,78),(62,62,60),(70,82,62)])
    for y in (188,238,288,338,388,438,478): c.flat(0,y,W,y+8,'#6a6056')
    c.flat(122,170,148,H,'#6a6056')
    # floresta no alto, castelo
    c.flat(0,0,W,60,'#23384a')
    for i in range(70): x=r.randint(-5,270);y=r.randint(26,74);c.poly([(x,y-22),(x+9,y),(x-9,y)],r.choice(['#2c5a48','#26503f','#33644c']),d=1)
    for x,w,h in ((78,30,86),(162,30,86),(104,62,66)):
        pedra(c,x,170-h,x+w,170,10,7,'#8d86a0',x)
        for q in range(x,x+w,8): c.rect(q,170-h-6,q+4,170-h,'#9b94ae',d=1)
    for x in (78,162): c.poly([(x-4,80),(x+15,48),(x+34,80)],'#5a4a78',d=2)
    c.rr(124,136,146,172,10,'#33202a');wins=[(90,104),(174,104),(116,118),(150,118),(90,128),(174,128)]
    for y in (188,238,288,338,388,438,486):
        x=r.randint(2,8)
        while x<250:
            w=r.randint(22,32)
            if not(x+w>116 and x<154): wins+=casa(c,x,y,w,r)
            x+=w+r.randint(6,12)
    base=c.a.copy();hs=Cv(W,H);casa(hs,117,300,36,random.Random(3))
    return base[...,:3].copy(),wins,hs.a
def cena4(t):
    if 4 not in S:
        r=random.Random(7);ps=[]
        for i in range(44):
            L=i%2==0;y=r.choice([192,242,292,342,392,442])+r.randint(0,5);x0=r.uniform(20,250);x1=r.uniform(8,112) if L else r.uniform(158,262)
            ps.append((x0,x1,y,L,r.uniform(1.0,3.2),r.uniform(1.6,2.6),r.randint(0,9)))
        bl=[];rr=random.Random(4)
        y=468
        while y>176: bl.append((y,rr.uniform(.88,1.12)));y-=9
        S[4]=(*mk4(),ps,bl)
    bg,wins,hs,ps,bl=S[4];b=bg.copy();p=max(0,min(1,(t-2.6)/5.4))**1.7;n=int(p*len(bl)+.001)
    topo=bl[n-1][0] if n else 999
    sp=3 if topo<300 else 0
    if sp: 
        l=hs.copy();l[:,135:,3]=0;q=hs.copy();q[:,:135,3]=0;paste(b,l,-6,0);paste(b,q,6,1)
    else: paste(b,hs,0,0)
    w=Cv(W,H)
    for i in range(n-1,-1,-1):
        y,k=bl[i];age=p*len(bl)-i;dy=-int(max(0,1-age*.8)*8)
        w.rect(128,y+dy,142,y+dy+15,mul(hx('#a39bb4'),k),d=2); w.line([(135,y+dy+5),(135,y+dy+10)] if i%2 else [(131,y+dy+8),(139,y+dy+8)],'#6b6480',1)
        if i%3==0:w.rect(127,y+dy-3,131,y+dy+2,'#b5adc6',d=1);w.rect(139,y+dy-3,143,y+dy+2,'#b5adc6',d=1)
    paste(b,w.a,0,0)
    dw=lp(t,6.6,9.4)
    fr=light(b,[(20,330,190,WARM,.42*lp(t,1,4)),(250,330,190,BLUE,.5*lp(t,1,4)),(135,20,330,(1,.55,.45),.65*dw)],np.array((.3,.31,.52))*(1+.25*dw))
    for i,(x,y) in enumerate(wins):
        if (i*7)%5: fr[y:y+3,x:x+3]=(255,206,110)
    for x0,x1,y,L,t0,d,sd in sorted(ps,key=lambda q:q[2]):
        q=lp(t,t0-.6,t0+d-.6);x=int(x0+(x1-x0)*q);mv=0<q<1;yy=y-(int(t*10+sd)%2 if mv else 0)
        col=(150,84,30) if L else (40,80,170)
        glow(fr,x+3,yy-7,17,col,.8*fl(t,sd))
        fr[yy-7:yy,x-1:x+2]=(48,30,40);fr[yy-9:yy-6,x-1:x+2]=(226,176,140);fr[yy-10:yy-6,x+3:x+5]=(255,190,80) if L else (150,205,255)
    if n and p<1:
        r=random.Random(n)
        for i in range(12): x=r.randint(120,150);y=topo+r.randint(6,20);fr[y:y+2,x:x+2]=(170,160,178)
    return fr
# ================= CENA 5
NM=[('ANA',0,9.1),('MARIA',1,9.4),('BRUNO',0,9.75),('JOÃO',1,10.1),('GABI',0,10.45),('PEDRO',1,10.8),('ISABEL',0,11.15),('SOFIA',1,11.5)]
def tag(n,A,s=8):
    q=('tag',n,A,s)
    if q not in _cc:_cc[q]=texto(n,'ps',s,(255,196,96) if A else (150,200,255),ob=2 if s>8 else 1)
    return _cc[q]
def cena5(t):
    if 5 not in S:
        c=Cv(W,H);pedra(c,0,0,134,H,30,16,'#7a5648',5);pedra(c,136,0,W,H,30,16,'#4e5a7c',6)
        m=Cv(18,H);pedra(m,2,0,16,H,14,12,'#a39bb4',9);m.outline()
        S[5]=dict(bg=c.a[...,:3].copy(),m=m.a,A=estandarte('A'),N=estandarte('N'),i=iria(2,look=0),n=noro(2,look=0),ib=iria(2,blink=True),nb=noro(2,blink=True),
          ta=texto('ALDRAVA','px700',28,(255,196,84)),tn=texto('NORVÃO','px700',28,(150,204,255)),la=texto('A - I','ps',16,(255,250,235)),ln=texto('J - Z','ps',16,(255,250,235)))
    s=S[5];b=s['bg'].copy();a=lp(t,.3,.9);n=lp(t,5.1,5.7)
    def bz(x): return 1-(1-x)**2*math.cos(x*7) if x<1 else 1
    if a: paste(b,s['A'],28,int(-120+168*bz(min(1,max(0,(t-.4)/.9)))))
    if n: paste(b,s['N'],164,int(-120+168*bz(min(1,max(0,(t-5.2)/.9)))))
    h=b.copy()
    paste(h,s['ib'] if 3<t<3.12 or 8.6<t<8.72 else s['i'],-17,158+int((1-a)*60)+int(t*1.6)%2);b[:,:135]=h[:,:135]
    h=b.copy();paste(h,s['nb'] if 7<t<7.12 or 10.2<t<10.32 else s['n'],119,158+int((1-n)*60)+int(t*1.6+.5)%2);b[:,135:]=h[:,135:]
    paste(b,s['m'],126,0)
    f=fl(t);fr=light(b,[(60,200,230,(1.05,.75,.48),1.15*a*f),(210,200,230,(.6,.78,1.15),1.15*n*f)],(.15,.13,.23))
    if t>1.0: x=s['ta'];paste(fr,x,67-x.shape[1]//2,296)
    if t>2.0: x=s['la'];paste(fr,x,67-x.shape[1]//2,325)
    if t>6.6: x=s['tn'];paste(fr,x,204-x.shape[1]//2,296)
    if t>5.6: x=s['ln'];paste(fr,x,204-x.shape[1]//2,325)
    for nm,z,t0 in NM:
        q=(t-t0)/1.25
        if 0<=q<1:
            e=ez(q);x=135+(68 if z else -68)*ez((q-.25)/.6);y=50+190*q*q+20*q;g=tag(nm,not z,16);paste(fr,g,int(x-g.shape[1]//2),int(y))
        elif 1<=q<1.25: glow(fr,203 if z else 67,262,40,(60,110,200) if z else (200,120,40),1-(q-1)*4)
    return fr
# ================= CENA 6
RUN=[('ANA',0,0,-.8),('JOÃO',1,1,-.6),('CAIO',0,2,-.2),('LUCAS',1,0,0),('BRUNO',0,1,.5),('MARIA',1,2,.6),('GABI',0,0,1.3),('PEDRO',1,1,1.3),('DAVI',0,2,1.9),('NINA',1,0,2.1),('IGOR',0,1,2.7),('RAFA',1,2,2.7),('ELISA',0,0,3.3),('TIAGO',1,1,3.5),('ISA',0,2,4.0),('SOFIA',1,0,4.2)]
def cena6(t):
    if 6 not in S:
        c=Cv(W,H);c.flat(0,0,W,110,'#1a2148')
        r=random.Random(3)
        for i in range(60): c.a[r.randint(0,80),r.randint(0,W-1),:3]=(190,200,240)
        pedra(c,0,104,W,318,28,14,'#7f7894',2)
        for x in range(-6,W,30): pedra(c,max(0,x),88,x+18,104,18,16,'#8f88a4',x)
        pedra(c,64,70,206,318,26,13,'#938cab',7)
        for x in range(64,206,26): c.rect(x,56,x+15,70,'#a29bb8',d=2)
        c.rr(80,132,190,380,54,'#5c5570',d=3);hole=c.rr(89,141,181,380,45,'#141433',hl=1,sh=1)
        rr=random.Random(9)
        for i in range(9): x=88+i*11;h=rr.randint(20,60);c.rect(x,318-h-40,x+13,318,'#232450',hl=1.2,sh=1,clip=hole);c.poly([(x-2,278-h),(x+6,268-h),(x+15,278-h)],'#2c2b5e',hl=1,sh=1,clip=hole)
        w=[(94+i*13,250+(i*17)%50) for i in range(7)]
        c.rect(0,316,W,H,'#6a5a50',hl=1,sh=1,ed=0)
        for i in range(500): x,y=rr.randint(0,W-1),rr.randint(318,H-1);c.a[y,x,:3]=rr.choice([(124,108,94),(88,74,68),(98,86,78)])
        for y,k in ((330,0),(350,1),(372,0),(398,1),(430,0)):
            for x in range(-10+k*18,W,38): c.line([(x,y),(x+20,y)],'#544640',1)
        ha=Cv(W,H);ha.a[...]=0
        g=Cv(100,190)
        for x in range(4,98,14): g.rect(x,0,x+4,178,'#8f98ac',d=1);g.poly([(x-1,178),(x+5,178),(x+2,187)],'#b7c0d2',d=1)
        for y in range(8,176,20): g.rect(0,y,98,y+4,'#7b8498',d=1)
        hole=hole.copy();hole[318:]=False
        S[6]=dict(bg=c.a[...,:3].copy(),hole=hole,g=g.a,A=estandarte('A'),N=estandarte('N'),w=w,sp={(i,f):morador(i*3+5,'AN'[z],f,flip=(z==0)) for i,(q,z,_,_) in enumerate(RUN) for f in range(4)})
    s=S[6];b=s['bg'].copy()
    q=min(1,max(0,(t-1.2)/4.4));st=math.floor(q*9)/9;st=st+ (1/9)*min(1,(q*9%1)*4) if q<1 else 1
    gy=int(-52+184*(.0+st)) -0
    lay=np.zeros((H,W,4),np.uint8);paste(lay,s['g'],87,min(130,gy-0));m=s['hole']&(lay[...,3]>0)
    for x,y in s['w']: b[y:y+3,x:x+3]=(255,206,110)
    b[m]=lay[m][:,:3]
    paste(b,s['A'],-7,130);paste(b,s['N'],199,130)
    f=fl(t);sh=2 if 5.6<t<5.75 else 0
    ps=[]
    for i,(nm,z,ln,t0) in enumerate(RUN):
        d=(t-t0)*46
        if 0<=d<165: ps.append((ln,i,nm,z,int(135-10+(d if z else -d)*1.),302+ln*21))
    ps.sort()
    for ln,i,nm,z,x,y in ps:
        fk=int(t*9+i)%4;b[y+26:y+28,max(0,x+3):x+17]=(b[y+26:y+28,max(0,x+3):x+17]*.6).astype(np.uint8);paste(b,s['sp'][(i,fk)],x,y-(fk%2))
    fr=light(b,[(42,250,210,WARM,1.25*f),(228,250,210,BLUE,1.35*f),(135,300,120,(1,.85,.7),.45)],(.27,.25,.42))
    for x,az in ((78,0),(192,1)):
        fr[196:222,x-1:x+2]=(80,52,36);glow(fr,x,190,38,(40,80,170) if az else (150,84,30),f);chama(fr,x,198,t,1.4,bool(az),az*3)
    for ln,i,nm,z,x,y in ps: g=tag(nm,not z);paste(fr,g,x+10-g.shape[1]//2,y-13-(int(t*9+i)%2))
    if t>5.6:
        r=random.Random(1)
        for i in range(26): k=(t-5.6);x=int(r.uniform(88,182)+r.uniform(-30,30)*k);y=int(316-r.uniform(4,30)*k**.6);fr[y:y+2,max(0,x):x+2]=(180,168,170) if k<.9 else fr[y:y+2,max(0,x):x+2]
    if sh: fr=np.roll(fr,2,0)
    return fr
# ================= CENA 7
KN=(2.7,3.65,4.6)
def cena7(t):
    if t>5.35: return np.zeros((H,W,3),np.uint8)
    if 7 not in S:
        c=Cv(W,640);pedra(c,0,0,W,400,34,17,'#575070',4)
        for x in (72,166): 
            c.rr(x-5,34,x+37,226,20,'#6d6480',d=3);c.rr(x,40,x+32,220,16,'#6f8ae0',hl=1.2,sh=1);c.flat(x+15,40,x+17,220,'#6d6480')
            for y in (90,140,190): c.flat(x,y,x+32,y+2,'#6d6480')
        for x in (-6,226): 
            c.rect(x,0,x+50,420,'#6f6888',d=6);c.rect(x-6,400,x+56,424,'#837b9e',d=3)
            for q in (12,24,36): c.line([(x+q,0),(x+q,398)],'#514a68',2)
        c.poly([(0,400),(270,400),(270,640),(0,640)],'#5a5272',hl=1,sh=1)
        ys=[400,414,432,456,488,530,582,640]
        for j,y in enumerate(ys[:-1]):
            for i in range(-6,12):
                k0=(y-300)/100;k1=(ys[j+1]-300)/100;x=(i-3)*26
                if (i+j)%2: c.poly([(135+x*k0,y),(135+(x+26)*k0,y),(135+(x+26)*k1,ys[j+1]),(135+x*k1,ys[j+1])],'#6a6286',hl=1,sh=1,ed=.8)
        # tablado
        c.poly([(70,392),(200,392),(214,408),(56,408)],'#8a82a4',d=3);c.rect(56,408,214,420,'#6d6588',d=2);c.poly([(56,420),(214,420),(230,436),(40,436)],'#8a82a4',d=3);c.rect(40,436,230,450,'#6d6588',d=2)
        c.poly([(112,392),(158,392),(170,450),(100,450)],'#7a2338',d=3)
        # trono
        c.poly([(98,250),(106,220),(116,236),(135,196),(154,236),(164,220),(172,250),(172,392),(98,392)],'#a098ba',d=5);c.rr(108,256,162,352,8,'#7a2338',d=4)
        for y in (274,298,322): 
            for x in (122,135,148): c.ell(x-1.5,y-1.5,x+1.5,y+1.5,'#d9a441',ed=0)
        c.rect(104,344,166,362,'#a5324a',d=3);c.rect(108,362,162,392,'#8a82a4',d=3)
        for x in (90,164): c.rr(x,316,x+16,392,4,'#b2aacb',d=3);c.ell(x-1,308,x+17,324,'#c4bcdb')
        c.ell(129,210,141,222,'#d9a441')
        l,r=coroa_metades(1);paste(c.a,l,108,318);paste(c.a,r,118,320)
        c0=c.a[...,:3].copy()
        # laje solta
        lj=Cv(120,50);lj.poly([(18,3),(102,3),(118,42),(2,42)],'#8d85a8',d=3);lj.poly([(2,42),(118,42),(118,47),(2,47)],'#4a4360',hl=1,sh=1);lj.line([(60,4),(56,14),(66,22),(58,31),(64,42)],'#241c38',1.6);lj.line([(66,22),(84,27),(94,38)],'#241c38',1.2);lj.line([(56,14),(38,20),(24,32)],'#241c38',1.2);lj.outline()
        S[7]=(c0,lj.a)
    bg,lj=S[7];b=bg.copy();i=[k for k in KN if t>=k];q=t-i[-1] if i else 9;n=len(i)
    up=0 if q>.22 else [3,5,8][n-1]*(1-q/.22);sh=0 if q>.3 else [2,3,5][n-1]*(1 if int(q*30)%2 else -1)*(1-q/.3)
    b[482:526,78:192]=(30,18,46);L=int(up);paste(b,lj,75,480-L)
    fr=light(b,[(135,250,260,MOON,.8),(135,500,130,MOON,.6),(135,512,90,(.8,.3,1.1),(0 if q>.6 else (.5+.3*n)*(1-q/.6)))],(.15,.14,.27))
    # feixes de luar
    if 'feixe' not in S:
        im=Image.new('L',(W,640));d=ImageDraw.Draw(im)
        for x in (72,166): d.polygon([(x,40),(x+32,40),(x+(-30 if x<135 else 62)+32,520),(x+(-30 if x<135 else 62)-24,520)],fill=1)
        by=np.tile(B,(161,68))[:640,:W];Y=np.linspace(1,.15,640)[:,None];S['feixe']=(np.array(im)>0)&(by<.55*Y)
    m=S['feixe'];fr[m]=np.clip(fr[m].astype(int)+(26,32,58),0,255)
    r=random.Random(6)
    for j in range(30): x=int(r.uniform(60,210)+4*math.sin(t+j));y=int((r.uniform(100,500)+t*7)%440+60);fr[y,x]=(170,184,232)
    if n and q<.9:
        for j in range(16+10*n): vx,vy=r.uniform(-70,70),r.uniform(-90,-20);x=int(135+vx*.6+vx*q);y=int(484+vy*q+120*q*q);fr[y:y+2,max(0,x):x+2]=(176,164,196)
        for j in range(8*n): x=r.randint(0,W-3);y=int(r.uniform(90,250)+q*q*420);fr[y:y+2,x:x+2]=(140,130,160)
    off=int(156*lp(t,.1,2.5))+int(sh);off=max(0,min(160,off));fr=fr[off:off+H].copy()
    return fr
S={}
F={1:cena1,2:cena2,3:cena3,4:cena4,5:cena5,6:cena6,7:cena7}
def quadro(k,t):
    fr=F[k](t).copy();legenda(fr,k,t)
    d=C[k][0]
    fi,fo={1:(0,0),2:(.2,.5),3:(.2,.3),4:(.3,.3),5:(.2,.2),6:(.2,.25),7:(.6,0)}[k]
    z=1.
    if fi and t<fi: z=t/fi
    if fo and t>d-fo: z=max(0,(d-t)/fo)
    if z<1: z=math.floor(z*6)/6; fr=(fr*z).astype(np.uint8)
    return fr
if __name__=='__main__':
    k=int(sys.argv[1]);n=round(C[k][0]*FPS);o=f'v/c{k}.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=1080:1920:flags=neighbor:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','17','-preset','veryfast',o],stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(quadro(k,i/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0: os.rename(o,f'v/c{k}.mp4');print(k,n)
