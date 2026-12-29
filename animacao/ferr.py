"""ferramentas de animacao usadas a partir do ep03: neve, bafo, palpebra, recorte, fundo refeito, balao"""
import base3
from base3 import *
def usa(ep,art):base3.EP=ep;base3.ART=art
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
def apaga(b,x,y,ww,h,k):
    p=b[max(0,y):y+h,max(0,x):x+ww];q=p.astype(int);lu=((q[...,0]>150)&(q[...,2]<150))|((q[...,2]>170)&(q[...,0]<190)&(q[...,1]>90));p[lu]=np.uint8(p[lu]*(1-k)+np.array((26,20,58))*k)
def desl(m,dx,dy):return cv2.warpAffine(m.astype(np.uint8),np.float32([[1,0,dx],[0,1,dy]]),(W,H))>0
def corte(n,polys,nome,fora=None):return corta(nome,n,polys,fora)
def limpo_(nome,n,ms,esp=9):
    "fundo do quadro n sem as camadas citadas"
    if ('lp',nome) not in S:
        f=f'{base3.EP}l_{nome}.png'
        if not os.path.exists(f):
            m=np.zeros((H,W),np.uint8)
            for q in ms:m=cv2.max(m,q)
            cv2.imwrite(f,preenche(A3(n),m,esp)[...,::-1])
        S[('lp',nome)]=cv2.imread(f)[...,::-1].copy()
    return S[('lp',nome)]
