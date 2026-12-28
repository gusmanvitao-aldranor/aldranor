import numpy as np, math, random
from PIL import Image, ImageDraw, ImageFont
W,H=270,480
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.
def hx(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16) for i in (0,2,4))
def mul(c,k): return tuple(int(max(0,min(255,v*k))) for v in c)
def shift(m,dx,dy):
    o=np.zeros_like(m);h,w=m.shape
    o[max(0,dy):h+min(0,dy),max(0,dx):w+min(0,dx)]=m[max(0,-dy):h+min(0,-dy),max(0,-dx):w+min(0,-dx)]
    return o
class Cv:
    """tela com camadas; cada camada ganha luz, sombra e contorno"""
    def __init__(s,w,h,S=1,bg=None):
        s.w,s.h,s.S=w,h,S; s.a=np.zeros((h,w,4),np.uint8)
        if bg: s.a[:]=(*bg,255)
    def _pts(s,p): return [(round(x*s.S),round(y*s.S)) for x,y in p]
    def layer(s,fn,c,hl=1.22,sh=.72,ed=.42,d=2,clip=None):
        if isinstance(c,str): c=hx(c)
        im=Image.new('1',(s.w,s.h));fn(ImageDraw.Draw(im));m=np.array(im)
        if clip is not None: m&=clip
        d=max(1,round(d*s.S*.7))
        col=np.zeros((s.h,s.w,3),np.uint8);col[:]=c
        if hl!=1: col[m&~shift(m,d,d)]=mul(c,hl)
        if sh!=1: col[m&~shift(m,-d-1,-d)]=mul(c,sh)
        if ed: 
            e=m&~(shift(m,1,0)&shift(m,-1,0)&shift(m,0,1)&shift(m,0,-1)); col[e]=mul(c,ed)
        s.a[m,:3]=col[m];s.a[m,3]=255
        return m
    def poly(s,p,c,**k): q=s._pts(p); return s.layer(lambda d:d.polygon(q,fill=1),c,**k)
    def ell(s,x0,y0,x1,y1,c,**k): q=s._pts([(x0,y0),(x1,y1)]); return s.layer(lambda d:d.ellipse(q,fill=1),c,**k)
    def rr(s,x0,y0,x1,y1,r,c,**k): q=s._pts([(x0,y0),(x1,y1)]); return s.layer(lambda d:d.rounded_rectangle(q,round(r*s.S),fill=1),c,**k)
    def rect(s,x0,y0,x1,y1,c,**k): q=s._pts([(x0,y0),(x1,y1)]); return s.layer(lambda d:d.rectangle(q,fill=1),c,**k)
    def flat(s,x0,y0,x1,y1,c): return s.rect(x0,y0,x1,y1,c,hl=1,sh=1,ed=0)
    def line(s,p,c,w=1): 
        q=s._pts(p); return s.layer(lambda d:d.line(q,fill=1,width=max(1,round(w*s.S))),c,hl=1,sh=1,ed=0)
    def outline(s,c=(12,8,20)):
        m=s.a[...,3]>0; o=(shift(m,1,0)|shift(m,-1,0)|shift(m,0,1)|shift(m,0,-1))&~m
        s.a[o]=(*c,255)
    def im(s): return Image.fromarray(s.a)
def paste(dst,src,x,y):
    """cola RGBA numpy em RGB numpy"""
    h,w=src.shape[:2];X0,Y0=max(0,x),max(0,y);X1,Y1=min(dst.shape[1],x+w),min(dst.shape[0],y+h)
    if X1<=X0 or Y1<=Y0: return
    s=src[Y0-y:Y1-y,X0-x:X1-x];m=s[...,3]>0
    d=dst[Y0:Y1,X0:X1]; d[m,:3]=s[m,:3]
    if dst.shape[2]==4: d[m,3]=255
_g={}
def light(img,lights,amb,steps=7):
    """luz quantizada com pontilhado, no jeito pixel art"""
    h,w=img.shape[:2]
    if (h,w) not in _g: _g[(h,w)]=(np.mgrid[0:h,0:w].astype(np.float32),np.tile(B,(h//4+1,w//4+1))[:h,:w].astype(np.float32))
    (Y,X),by=_g[(h,w)]
    L=np.empty((h,w,3),np.float32);L[:]=amb
    for x,y,r,c,k in lights:
        d=np.sqrt((X-x)**2+((Y-y))**2)/r
        f=np.clip(1-d,0,1)**1.3*k
        f=np.floor(f*steps+by)/steps
        L+=f[...,None]*np.array(c,np.float32)
    return np.clip(img[...,:3]*L,0,255).astype(np.uint8)
# ---------------- PERSONAGENS (unidades 64x104) ----------------
SK='#e8b58c'
def face(c,look=0,mood='bravo',eye='#5a3a1e',blink=False,sk=SK,brow='#3a1c14',cx=32):
    for sx in (-1,1):
        x=cx+sx*7
        if blink: c.line([(x-3,30),(x+3,30)],brow)
        else:
            c.flat(x-3,26,x+2.6,31.6,'#fff6e8'); c.flat(x-1.6+look,26,x+1.6+look,31.6,eye); c.flat(x-.5+look,27.6,x+.8+look,30.4,'#1a0f18')
            c.flat(x-1.5+look,26.4,x-.8+look,27.2,'#ffffff')
            c.line([(x-3.4,25.4),(x+3,25.4)],'#2a141c')
        if mood=='bravo': c.line([(x-sx*4,24),(x+sx*4,21.4)],brow,1.5)
        elif mood=='triste': c.line([(x-sx*4,20.6),(x+sx*4,23)],brow,1.5)
        else: c.line([(x-4,21.6),(x+4,21.6)],brow,1.4)
    c.line([(cx,32),(cx-1,34)],mul(hx(sk),.72))
    if mood=='triste': c.line([(cx-3,38.4),(cx,37.4),(cx+3,38.4)],'#8a3f3a')
    else: c.line([(cx-3,37.6),(cx+3,37.6)],'#8a3f3a')
def iria(S=1,look=0,mood='bravo',arm=None,blink=False):
    c=Cv(int(84*S),int(108*S),S)
    ox=10
    P=lambda p:[(x+ox,y+2) for x,y in p]
    hair,hd='#b8431f','#8f2f18'
    # cabelo de tras
    c.poly(P([(15,20),(20,9),(32,5),(45,9),(50,20),(53,42),(50,62),(43,68),(21,68),(13,60),(12,40)]),hd)
    # vestido
    c.poly(P([(24,44),(40,44),(44,62),(54,102),(10,102),(20,62)]),'#d9791f',d=3)
    c.poly(P([(28,62),(36,62),(40,102),(24,102)]),'#f3dfb4',d=2)
    for y in (72,82,92): c.poly(P([(32,y-3),(34.5,y),(32,y+3),(29.5,y)]),'#d9791f',hl=1,sh=1,ed=.7)
    c.poly(P([(10,98),(54,98),(54,102),(10,102)]),'#ffc94a')
    c.poly(P([(22,59),(42,59),(43,64),(21,64)]),'#7a3a16'); c.rect(29+ox,60.5,35+ox,66.5,'#ffd35c')
    # capa curta
    c.poly(P([(22,43),(42,43),(50,54),(43,60),(32,54),(21,60),(14,54)]),'#8c2320')
    c.ell(29+ox,49,35+ox,55,'#ffd35c')
    # bracos
    def sleeve(p,h): 
        c.poly(P(p),'#e88d2c'); c.ell(h[0]-3.4+ox,h[1]-1.4,h[0]+3.4+ox,h[1]+5.4,SK)
    sleeve([(16,51),(23,52),(20,72),(11,72)],(15,72))
    if arm is None: sleeve([(41,52),(48,51),(53,72),(44,72)],(49,72))
    # pescoco, cabeca
    c.rect(28+ox,39,36+ox,47,'#c98f69',hl=1)
    c.rr(17+ox,14,47+ox,43,11,SK,d=2)
    face(c,look,mood,'#3f7a3a',blink,cx=32+ox)
    c.flat(20.5+ox,34,23.5+ox,35.6,'#e08f73'); c.flat(40.5+ox,34,43.5+ox,35.6,'#e08f73')
    # franja
    c.poly(P([(14,30),(14,17),(20,8),(32,4),(44,8),(50,17),(50,30),(46,24),(43,16),(36,12),(29,18),(20,20),(17,26)]),hair)
    c.line(P([(24,10),(20,15)]),'#e8743a');c.line(P([(38,8),(43,13)]),'#e8743a')
    # mechas da frente e tranca
    c.poly(P([(14,26),(19,26),(20,44),(17,56),(12,48)]),hair)
    for i in range(5): c.ell(44+ox+i*.3,36+i*6,52+ox+i*.3,44+i*6,hair)
    c.rect(45.5+ox,67,51+ox,69.5,'#ffd35c')
    # tiara
    c.line(P([(18,14),(32,11),(46,14)]),'#ffd35c',1.8); c.poly(P([(32,6),(35,10),(32,14),(29,10)]),'#ff5a3c')
    if arm is not None:
        ax,ay=arm; c.poly(P([(40,51),(47,51),(ax,ay-4),(ax-1,ay+4),(40,60)]),'#e88d2c'); c.rr(ax-3+ox,ay-2,ax+7+ox,ay+6,3,SK)
    c.outline(); return c.a
def noro(S=1,look=0,mood='bravo',arm=None,blink=False):
    c=Cv(int(84*S),int(108*S),S); ox=10
    P=lambda p:[(x+ox,y+2) for x,y in p]
    hair='#2b2433'
    c.poly(P([(12,48),(52,48),(60,100),(50,97),(42,101),(22,101),(14,97),(4,100)]),'#1f3560',d=3) # capa
    c.poly(P([(21,78),(31,78),(30,100),(20,100)]),'#3a3440'); c.poly(P([(33,78),(43,78),(44,100),(34,100)]),'#3a3440')
    c.poly(P([(19,92),(31,92),(31,102),(16,102)]),'#5b3a28'); c.poly(P([(33,92),(45,92),(48,102),(33,102)]),'#5b3a28')
    c.poly(P([(19,46),(45,46),(46,68),(47,84),(32,87),(17,84),(18,68)]),'#3f6fb0',d=3)
    c.poly(P([(28,48),(36,48),(36,86),(28,86)]),'#2c4f86',hl=1,sh=1,ed=.7)
    c.poly(P([(17,66),(47,66),(47,71),(17,71)]),'#4a2f22'); c.rect(28+ox,66,36+ox,74,'#b9c4d0')
    def sleeve(p,h): c.poly(P(p),'#345c98'); c.poly(P([(h[0]-5,h[1]-8),(h[0]+5,h[1]-8),(h[0]+4,h[1]),(h[0]-4,h[1])]),'#5b3a28'); c.ell(h[0]-3.8+ox,h[1]-1,h[0]+3.8+ox,h[1]+6.6,'#d79f78')
    sleeve([(40,50),(50,50),(55,72),(45,72)],(50,72))
    if arm is None: sleeve([(14,50),(24,50),(19,72),(9,72)],(14,72))
    c.rect(27+ox,39,37+ox,48,'#b57f5c',hl=1)
    # gola de pele
    for x,y in ((14,46),(20,49),(26,51),(32,52),(38,51),(44,49),(50,46)): c.ell(x-5+ox,y-3,x+5+ox,y+7,'#a89a8c',ed=.6)
    c.poly(P([(44,44),(56,46),(58,56),(46,56)]),'#8d9aab') # ombreira
    c.rr(17+ox,14,47+ox,43,9,'#d79f78',d=2)
    # barba curta
    c.poly(P([(17,31),(20,34),(26,34),(28,33.6),(36,33.6),(38,34),(44,34),(47,31),(46,39),(40,44),(24,44),(18,39)]),'#3a3040',hl=1.1,sh=.8)
    c.rr(27+ox,36.6,37+ox,41,1.5,'#d79f78',hl=1,sh=1,ed=0)
    face(c,look,mood,'#3c78c8',blink,sk='#d79f78',brow='#1c1622',cx=32+ox)
    c.line(P([(41,17),(44,26)]),'#a85a4c',1.2) # cicatriz
    c.poly(P([(14,26),(13,16),(18,8),(24,6),(27,2),(33,5),(40,3),(44,8),(51,14),(50,26),(47,22),(45,15),(38,17),(33,13),(27,18),(20,16),(17,22)]),hair,hl=1.6)
    if arm is not None:
        ax,ay=arm; c.poly(P([(24,51),(17,51),(ax+3,ay-4),(ax+4,ay+5),(24,61)]),'#345c98'); c.poly(P([(ax+2,ay-5),(ax+9,ay-6),(ax+10,ay+5),(ax+3,ay+6)]),'#5b3a28'); c.rr(ax-6+ox,ay-2,ax+4+ox,ay+7,3,'#d79f78')
    c.outline(); return c.a
def coroa(S=1,crack=0.):
    c=Cv(int(44*S),int(34*S),S); g='#f0b429'
    c.poly([(4,8),(12,16),(16,4),(22,14),(28,4),(32,16),(40,8),(37,30),(7,30)],g,hl=1.3,sh=.66)
    c.poly([(7,24),(37,24),(37,30),(7,30)],'#d08f1c')
    for x,y,k in ((4,8,'#ffe28a'),(16,4,'#ffe28a'),(28,4,'#ffe28a'),(40,8,'#ffe28a')): c.ell(x-2.4,y-2.4,x+2.4,y+2.4,k)
    c.ell(11,24.5,16,29.5,'#e0483a'); c.ell(28,24.5,33,29.5,'#4a8be0'); c.poly([(22,23),(25,27),(22,31),(19,27)],'#f6f0ff')
    c.outline()
    if crack:
        pts=[(22,13),(24,17),(20,20),(23,24),(21,27),(23,32)]; n=max(2,int(1+crack*5)); c.line(pts[:n],'#1a0c12',1.6)
    return c.a
def coroa_metades(S):
    a=coroa(S,1);w=a.shape[1];l=a.copy();r=a.copy()
    for y in range(a.shape[0]):
        cut=w//2+int(1.6*S*math.sin(y/S*.9)); l[y,cut:,3]=0; r[y,:cut,3]=0
    return l,r
def rei_deitado():
    c=Cv(70,64)
    c.rr(4,6,66,48,9,'#d9d2e6',sh=.8); c.rr(9,2,61,30,8,'#efe9f7',sh=.8)
    c.ell(17,10,53,40,'#d8d3da') # cabelo
    c.rr(21,11,49,40,10,'#dba98a')
    for x in (28,42): c.line([(x-3,25),(x+3,25)],'#5a3b36'); c.line([(x-4,20),(x+4,21)],'#cfc9d2',2)
    c.line([(35,26),(34,30)],'#a87560')
    c.poly([(20,30),(27,31),(35,33),(43,31),(50,30),(50,44),(43,56),(35,62),(27,56),(20,44)],'#e9e5ee',sh=.75)
    c.line([(32,36),(38,36)],'#8a4b45'); c.line([(30,44),(33,54)],'#b9b2c4');c.line([(40,43),(37,55)],'#b9b2c4')
    c.outline(); return c.a
def rei_close(lid=.5,look=(0,0),mouth=0.,S=1):
    c=Cv(230,300)
    c.rr(2,30,228,230,34,'#b9b0cc',sh=.8,d=6); c.rr(12,14,218,170,34,'#d9d2e6',sh=.82,d=6)
    c.line([(40,60),(60,90)],'#b3aac6',2);c.line([(196,50),(178,84)],'#b3aac6',2)
    c.poly([(48,90),(56,44),(90,18),(140,18),(174,44),(182,90),(192,170),(178,214),(52,214),(38,170)],'#bdb7c6',d=5)
    c.ell(44,96,66,132,'#cf9a7c',d=3); c.ell(164,96,186,132,'#cf9a7c',d=3)
    m=c.rr(56,36,174,190,44,'#dba98a',d=6)
    dk=mul(hx('#dba98a'),.74)
    for y,a in ((60,34),(68,40),(76,30)): c.line([(115-a,y+3),(115-a//2,y),(115+a//2,y),(115+a,y+3)],dk,1)
    c.poly([(60,130),(76,138),(74,160),(62,156)],mul(hx('#dba98a'),.84),hl=1,sh=1,ed=0); c.poly([(170,130),(154,138),(156,160),(168,156)],mul(hx('#dba98a'),.84),hl=1,sh=1,ed=0)
    for sx in (-1,1):
        x=115+sx*29;y=110
        c.ell(x-19,y-15,x+19,y+17,mul(hx('#dba98a'),.72),hl=1,sh=1,ed=0)
        h=13*lid
        if lid>.06:
            e=c.ell(x-15,y-h,x+15,y+h*.85,'#fbf3ea',hl=1,sh=.86,ed=.3)
            px,py=x+look[0],y+look[1]
            r=6.5
            c.ell(px-r,py-r,px+r,py+r,'#7fa0b8',clip=e,ed=.4); c.ell(px-2.6,py-2.6,px+2.6,py+2.6,'#120c18',clip=e,hl=1,sh=1,ed=0); c.ell(px-4.5,py-4.5,px-2.4,py-2.4,'#ffffff',clip=e,hl=1,sh=1,ed=0)
        c.line([(x-15,y-h),(x,y-h-3),(x+15,y-h)],'#7a4d40',2)
        c.line([(x-12,y+17),(x,y+21),(x+12,y+17)],dk,1)
        b=-7*lid
        c.poly([(x-sx*17,y-20+b*.4),(x-sx*4,y-27+b),(x+sx*18,y-22+b),(x+sx*21,y-14+b),(x+sx*2,y-19+b),(x-sx*16,y-13+b*.4)],'#efebf3',sh=.78)
    c.poly([(108,112),(122,112),(129,142),(122,148),(108,148),(101,142)],'#d39d7e',d=3); c.flat(106,144,110,146,'#8a5748');c.flat(120,144,124,146,'#8a5748')
    # barba
    c.poly([(54,132),(66,150),(84,158),(115,154),(146,158),(164,150),(176,132),(180,186),(166,240),(140,276),(115,296),(90,276),(64,240),(50,186)],'#e9e5ee',sh=.76,d=6)
    if mouth>.02:
        h=4+16*mouth; c.ell(99,170-h*.4,131,170+h,'#3a1220',hl=1,sh=1,ed=.4); 
        if mouth>.4: c.ell(105,170+h*.45,125,170+h-1,'#8a3440',hl=1,sh=1,ed=0)
    else: c.line([(102,172),(128,172)],'#8a5a5c',2)
    c.poly([(115,152),(98,152),(76,164),(66,182),(84,178),(104,170),(115,164),(126,170),(146,178),(164,182),(154,164),(132,152)],'#f6f3f9',sh=.8,d=4)
    rnd=random.Random(4)
    for i in range(26):
        x=rnd.randint(68,162);y=rnd.randint(192,250); c.line([(x,y),(x+(115-x)*.16,y+rnd.randint(10,22))],'#c4bdd0' if i%3 else '#ffffff',1)
    c.outline(); return c.a
# ---------------- MORADORES ----------------
def morador(seed,time,f=0,flip=False):
    r=random.Random(seed); c=Cv(20,28)
    sk=r.choice(['#f0c39c','#d79f78','#a96f4c','#7a4a32']); hr=r.choice(['#2b1d1a','#6b3a1e','#c98a3a','#8c2f1c','#d8d0c8','#1d1a26'])
    rp=r.choice(['#d9791f','#b8431f','#e8a83a','#a8541f'] if time=='A' else ['#3f6fb0','#2c4f86','#4f93b8','#4a5a9a'])
    l=[(7,12),(5,14),(7,12),(9,10)][f%4]
    c.flat(l[0]-1,21,l[0]+1,26,'#33262e'); c.flat(l[1]-1,21,l[1]+1,26-(f%2),'#33262e')
    sai=r.random()<.4
    c.poly([(6,13),(14,13),(16 if sai else 15,23),(4 if sai else 5,23)],rp,d=1)
    c.flat(5,18,15,19,mul(hx(rp),.5))
    a=(f%2)*2; c.rect(3,14+a,5,19+a-1,sk,hl=1,sh=1,ed=.6); c.rect(15,15-a+1,17,20-a,sk,hl=1,sh=1,ed=.6)
    if r.random()<.45: c.rr(3,3,17,15,5,hr,d=1)
    c.rr(4,3,16,14,4,sk,d=1); c.poly([(3,8),(4,3),(8,1),(13,1),(16,3),(17,8),(14,5),(7,6)],hr,d=1)
    c.flat(8,9,9,10,'#1a0f18'); c.flat(13,9,14,10,'#1a0f18')
    c.outline(); a=c.a
    return a[:,::-1].copy() if flip else a
# ---------------- BRASOES ----------------
def estandarte(t):
    c=Cv(78,112); A=t=='A'
    base,dk,mt=('#c8551c','#8f3112','#ffd35c') if A else ('#2f5da6','#1c3a70','#cfd9e6')
    c.rect(2,2,76,7,'#5b3a28'); c.ell(-1,1,6,8,mt); c.ell(72,1,79,8,mt)
    c.poly([(8,7),(70,7),(70,94),(39,110),(8,94)],dk,d=3); c.poly([(13,7),(65,7),(65,90),(39,103),(13,90)],base,d=3)
    if A:
        c.poly([(39,20),(47,33),(52,31),(58,48),(56,62),(48,72),(30,72),(22,62),(20,49),(27,37),(31,42),(33,30)],'#ffb52e',d=3)
        c.poly([(40,40),(46,51),(49,60),(44,69),(34,69),(29,60),(33,50),(36,54)],'#fff0a8',ed=.8)
        c.poly([(24,76),(54,72),(55,77),(25,81)],'#5b2a14');c.poly([(24,72),(54,76),(53,81),(23,77)],'#7a3a1a')
    else:
        c.poly([(26,22),(54,22),(57,31),(50,36),(30,36),(23,31)],'#8d9aab')
        c.poly([(29,34),(51,34),(52,50),(47,66),(36,80),(28,86),(36,68),(36,52)],'#f4f0e2',d=3)
        c.line([(40,42),(43,42)],'#b9b2a0');c.line([(33,28),(47,28)],'#5a6678',2)
    c.outline(); return c.a
# ---------------- TEXTO ----------------
_f={}
def font(n,s):
    if (n,s) not in _f: _f[(n,s)]=ImageFont.truetype(f'/home/claude/fontes/{n}.ttf',s,layout_engine=ImageFont.Layout.BASIC)
    return _f[(n,s)]
def texto(t,n='px500',s=20,c=(255,250,235),o=(14,8,22),ob=2):
    f=font(n,s); b=f.getbbox(t); w,h=b[2]-b[0]+2*ob+2,b[3]-b[1]+2*ob+2
    im=Image.new('1',(w+s,h)); d=ImageDraw.Draw(im); d.fontmode='1'; d.text((ob-b[0]+1,ob-b[1]+1),t,fill=1,font=f); m=np.array(im); w=int(np.nonzero(m.any(0))[0].max())+ob+2; m=m[:,:w]
    a=np.zeros((h,w,4),np.uint8); q=m.copy()
    for dx in range(-ob,ob+1):
        for dy in range(-ob,ob+1): q|=shift(m,dx,dy)
    a[q]=(*o,255); a[m]=(*c,255); return a
