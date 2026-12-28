import v3,v4,v4b
from v4 import *
ORD=[31,32,33,34,35,36,37,38,39,40]
D={31:7.8,32:8.5,33:5.5,34:7.2,35:7.0,36:3.6,37:6.5,38:4.3,39:6.6,40:6.3}
VO.clear();VO.update({k:[(s,0,9)] for k,s in zip(ORD,(1.9,.3,.4,.3,.2,.4,.3,.3,.35,.3))})
TX.clear();TX.update({31:[(0,'Este reino já tem'),(.98,'os primeiros seguidores.'),(2.54,'Mas, debaixo do trono,'),(3.82,'a coisa continua batendo.')],
32:[(0,'Toda noite,'),(.7,'três batidas.'),(1.74,'Íria acha que é Noro'),(2.78,'cavando um túnel.'),(3.86,'Noro acha que é Íria.'),(5.08,'E nenhum dos dois'),(6.08,'tem coragem de ir olhar.')],
33:[(0,'Mas naquela manhã,'),(1.14,'pela primeira vez desde a guerra,'),(2.9,'apareceu gente na estrada.')],
34:[(0,'Bento guardava um lado do portão.'),(1.74,'Runa guardava o outro.'),(3.22,'E os dois faziam'),(4.16,'a mesma pergunta:'),(5.3,'qual é o seu nome?')],
35:[(0,'Da letra A até a letra I,'),(1.2,'para Aldrava.'),(2.24,'Da letra J até a letra Z,'),(3.84,'para Norvão.'),(4.7,'Parecia uma regra simples.')],
36:[(0,'Até chegarem'),(.62,'Ana e Jonas,'),(1.42,'de mãos dadas.')],
37:[(0,'Eles pediram pra ficar juntos.'),(1.74,'Bento olhou pra Íria.'),(2.92,'Runa olhou pra Noro.'),(4.02,'E ninguém respondeu.')],
38:[(0,'À meia-noite,'),(.88,'a grade caiu entre os dois.')],
39:[(0,'Jonas gritou'),(.7,'que ia voltar.'),(1.72,'Ana só colocou'),(2.52,'a mão na barriga.'),(3.56,'Ele ainda não sabia.')],
40:[(0,'Comenta o seu nome.'),(1.04,'De que lado da grade'),(2.3,'você ia cair?')]})
v3.DEST=v3.DEST+('primeiros','três','batidas','túnel','gente','estrada','pergunta','regra','mãos','juntos','ninguém','grade','caiu','meia-noite','barriga','sabia','lado','cair','voltar')
COR.update({'Ana':(255,176,72),'Jonas':(128,186,255)});CP.clear()
for k,l in TX.items():
    e=J[str(k)]['d'];CP[k]=[(real(k,a),real(k,l[i+1][0]) if i+1<len(l) else VO[k][0][0]+e+.35,tx) for i,(a,tx) in enumerate(l)]
K2=1920/1672
def tocha2(b,src,t,k=1.):
    for x,sd in ((104,0),(979,3)): flama(b,src,x,752,892,56,t,sd,11)
    glow(b,104,840,420,(255,130,40),k*(.45*fl(t)-.1));glow(b,979,840,420,(40,120,255),k*(.55*fl(t,3)-.1))
def tremor(t,ts,a=14,d=.3):
    for q in ts:
        if q<=t<q+d:return a*math.sin((t-q)*80)*(1-(t-q)/d)
    return 0
V.BLK=99;V.KN=(.3,.9,1.5)
def s31(t):
    b=c7(t);a=1-lp(t,3.9,4.2)
    if a>0:
        b[:760]=(b[:760]*(1-.5*a*np.linspace(1,0,760)[:,None,None])).astype(np.uint8);cen(b,tt('EPISÓDIO','px700',34,CL,3),540,210,a);cen(b,tt('2','ps',56,(255,220,120),3),540,345-(20 if t<.12 else 0),a)
    return b
def s32(t):
    s=L_('janelas');b=s.copy();flama(b,s,145*K,268*K2,376*K2,52,t,1,10)
    b=respira(b,(60,440,520,1150),t,6,1.8);b=respira(b,(560,440,1060,1150),t,6,1.6,1.5)
    d1=lp(t,2.0,2.15)-lp(t,4.1,4.25);d2=lp(t,4.1,4.25)-lp(t,5.35,5.5)
    o=np.zeros_like(b);o[:,:540]=esc(b[:,:540].copy(),1-.62*d2);o[:,540:]=esc(b[:,540:].copy(),1-.62*d1);glow(o,145*K,330*K2,420,(255,130,40),(1-.7*d2)*(.42*fl(t)-.08));glow(o,890,350,320,(60,100,220),(1-.7*d1)*.16)
    kn=(1.2,1.62,2.04);j=tremor(t,kn,16);R=random.Random(4)
    for q in kn:
        if q<=t<q+.9:
            for i in range(26): px(o,R.uniform(0,W)//6*6,(R.uniform(0,300)+(t-q)**2*1500)//6*6,R.choice([6,12]),(120,104,150))
    z=1.05+.55*d1*0+.05*lp(t,0,8);cx=540-190*d1+190*d2;z+=.22*max(d1,d2);return cam(o,cx,760,z,0,j)
LT=[(113,943),(362,815),(353,705),(514,630),(530,566),(607,502),(692,450),(750,383)]
BX=[(88,790,298,1018),(243,706,384,870),(332,606,467,752),(422,546,528,670),(516,488,614,598),(595,436,680,528),(681,390,767,472),(740,340,800,401)]
def s33(t):
    b=L_('estrada').copy()
    for i,(a,c,d_,e) in enumerate(BX):
        up=abs(math.sin(t*6.5+i*1.1))*(9-i*.8);b=deform(b,(int(a*K),int(c*K2),int(d_*K),int(e*K2)),lambda ux,uy:(0*ux,up*np.clip(np.minimum(uy,1-uy)*8,0,1)*np.clip(np.minimum(ux,1-ux)*8,0,1)))
    for i,(x,y) in enumerate(LT): glow(b,x*K,y*K2,int(150-13*i),(255,150,50),.55*fl(t,i)-.1)
    glow(b,188*K,170*K2,340,(255,130,70),.28+.04*math.sin(t*2))
    R=random.Random(2)
    for i in range(30): x=(R.uniform(0,W)+t*22)%W;y=R.uniform(300,1300)+14*math.sin(t+i);k=.4+.6*abs(math.sin(t*1.5+i));px(b,x//6*6,y//6*6,6,(int(255*k),int(190*k),int(110*k)))
    e=lp(t,.2,3.4);z=1.85-.8*e+.05*lp(t,3.4,5.5);return cam(b,900-330*e,330+430*e,z)
def viaj(i,z):
    q=('vj',i,z)
    if q not in S:
        x,y,w,h=[(31,42,360,392),(552,48,346,389),(32,462,358,379),(559,466,339,378),(33,869,344,375),(556,879,339,366),(32,1269,371,377),(532,1271,360,375)][i]
        a=cv2.cvtColor(cv2.imread('g/viaj.png',-1),cv2.COLOR_BGRA2RGBA)[y:y+h,x:x+w].copy();a[...,3]=np.where(a[...,3]>140,255,0);S[q]=cv2.resize(a,None,fx=z,fy=z,interpolation=cv2.INTER_AREA)
    return S[q]
def anda(b,im,x,yb,nm,c,t,s,ap=1.,mv=1):
    h,w=im.shape[:2];ph=t*10+s*1.3;up=abs(math.sin(ph))*mv;M=cv2.getRotationMatrix2D((w/2,h/2),4*math.sin(ph)*mv,1);M[:,2]+=20;im=cv2.warpAffine(im,M,(w+40,h+40),flags=cv2.INTER_NEAREST)
    som_(b,x,yb,w*.8);cola(b,im,x-w/2-20,yb-h-20-13*up,ap);L0=-1 if (s%2==0) else 1;glow(b,x+L0*w*.38,yb-h*.32,130,(255,160,60),.4*fl(t,s)*ap)
    if nm:g=tt(nm,'px700',24,c,2,2);cola(b,g,x-g.shape[1]//2,yb-h-13*up-g.shape[0]-8,ap)
def qual():
    if 'ql' not in S:
        a=tt('OUAL É O','px700',30,CL,3).copy();k=4;ys,xs=np.nonzero((a[...,0]>200)&(a[...,3]>0));x0=xs.min();ln=xs[xs<x0+90];xe=0
        col=((a[...,0]>200)&(a[...,3]>0)).any(0);xe=x0
        while col[xe]:xe+=1
        m=((a[...,0]>200)&(a[...,3]>0))[:,x0:xe];yb=np.nonzero(m.any(1))[0].max()+1
        a=np.pad(a,((0,16),(0,0),(0,0)));w=8
        for (dx,dy,cc,g) in ((0,0,(14,8,22),12),(0,0,CL,0)):
            a[max(0,yb-24-g):yb+8+g,xe-24-g:xe-8+g][...,:3]=cc if g else a[max(0,yb-24):yb+8,xe-24:xe-8][...,:3]
        b=tt('OUAL É O','px700',30,CL,3);b=np.pad(b,((0,16),(0,0),(0,0)));L_o=b.copy();yy,xx=yb,xe
        o=b.copy();o[yy-4:yy+20,xx-28:xx+12]=(14,8,22,255);keep=(b[...,0]>200);o[keep]=b[keep];o[yy-20:yy-8,xx-28:xx-16]=(*CL,255);o[yy-8:yy+8,xx-16:xx-4]=(*CL,255);S['ql']=o
    return S['ql']
def s34(t):
    s=L_('listas');b=s.copy();tocha2(b,s,t,.5);b=respira(b,(20,940,330,1300),t,6,2.);b=respira(b,(750,980,1060,1300),t,6,1.8,1)
    if t<1.98:return cam(b,190,1130,1.8+.06*t)
    if t<3.45:return cam(b,905,1150,1.8+.06*(t-1.98))
    q=t-3.45;x=540-190*(1-ez(q/1.3));mv=1 if q<1.3 else 0
    anda(b,viaj(1,.72),x,1400,None,None,t,1,min(1,q/.2),mv)
    if t>5.6:
        a=lp(t,5.6,5.75);b[:620]=(b[:620]*(1-.55*a*np.linspace(1,0,620)[:,None,None])).astype(np.uint8);cen(b,qual(),540,215-int(20*(1-a)),a);cen(b,tt('SEU NOME?','px700',42,(255,220,120),3),540,330-int(20*(1-a)),a)
    return cam(b,540,960,1.04+.03*q)
FL=[('BRUNO',0,0,-.6),('LUIZA',1,1,-.2),('CARLA',0,6,.55),('MATEUS',1,7,.95),('FELIPE',0,4,1.7),('OLGA',1,5,2.1),('DIEGO',0,2,2.85),('SARA',1,3,3.25),('HEITOR',0,0,4.0),('LARA',1,1,4.4),('EDU',0,4,5.1),('PAULO',1,7,5.5)]
def s35(t):
    s=L_('listas');b=s.copy();tocha2(b,s,t,.5);b[:700]=(b[:700]*np.linspace(.42,1,700)[:,None,None]).astype(np.uint8)
    for i,(n,z,im,t0) in enumerate(FL):
        d=(t-t0)*300
        if 0<d<840: anda(b,viaj(im,.72),540+(d if z else -d),1410+(i//2%2)*26,n,AZ if z else OR,t,z+2*i,min(1,d/60))
    for tx,x,t0,y,f,z_,c in (('A - I',285,.35,215,'ps',16,CL),('ALDRAVA',285,1.45,330,'px700',28,OR),('J - Z',795,2.5,215,'ps',16,CL),('NORVÃO',795,4.05,330,'px700',28,AZ)):
        if t>t0:cen(b,tt(tx,f,z_,c),x,y-int(24*(1-lp(t,t0,t0+.12))))
    return b
def base_casal(t,nomes):
    s=L_('casal');b=s.copy();tocha2(b,s,t);b=respira(b,(210,600,540,1120),t,6,2.);b=respira(b,(545,570,860,1120),t,6,1.8,1)
    for n,x,y,c,t0 in (('ANA',375,520,OR,nomes[0]),('JONAS',700,475,AZ,nomes[1])):
        if t>t0:cen(b,tt(n,'px700',30,c,2,3),x,y-int(20*(1-lp(t,t0,t0+.12))))
    return b
def s36(t):
    b=base_casal(t,(1.0,1.45));e=lp(t,.7,2.3);return cam(b,530,1090-150*e,2.4-1.3*e)
def s37(t):
    if t<2.02:return cam(base_casal(t,(9,9)),540,860,1.35+.08*t)
    s=L_('topo');b=s.copy();b=respira(b,(40,560,480,890),t,5,1.6);b=respira(b,(560,500,1040,880),t,5,1.5,1);glow(b,480*K,152*K2,330,(90,110,255),.22+.05*math.sin(t*1.5))
    b=deform(b,(330,430,520,930),lambda ux,uy:(7*np.sin(t*2.6+uy*4)*np.sin(np.pi*ux)*np.sin(np.pi*uy),0*ux))
    if t<3.2:return cam(b,300,400,1.75+.08*(t-2.02))
    if t<4.32:return cam(b,790,390,1.75+.08*(t-3.2))
    return cam(b,540,820,1.22-.2*lp(t,4.32,6.5))
def grade2():
    if 'gr2' not in S:
        s=L_('soltas');m=np.zeros((H,W),np.uint8);b=s.copy();y0,y1=int(238*K2),int(470*K2);P=y1-y0
        for y in range(y1,H,1): pass
        for a,c in ((3,80),(226,302),(433,510),(646,722),(866,941)):
            a,c=int(a*K),int(c*K);t=s[y0:y1,a:c];m[:,a:c]=255
            for y in range(y1,int(1118*K2),P): h=min(P,int(1118*K2)-y);b[y:y+h,a:c]=t[:h]
        for a,c in ((160,238),(1118,1192)): m[int(a*K2):int(c*K2)]=255
        S['gr2']=(b,m)
    return S['gr2']
SL=1.72
def s38(t):
    if t<SL:
        s=L_('maos');b=s.copy();q=3*math.sin(t*26)*lp(t,.3,1.5);b=deform(b,(0,330,1080,1330),lambda ux,uy:(q*np.sin(np.pi*ux)*np.sin(np.pi*uy),2*q*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
        if t>SL-.16:
            g,m=grade2();dy=int(H*(SL-t)/.16*.8);
            if dy<H: b[:H-dy][m[dy:]>0]=g[dy:][m[dy:]>0]
        return cam(b,540,950,1.18+.12*lp(t,0,SL))
    s=L_('soltas');q=t-SL;b=s.copy();glow(b,100,1040,300,(255,130,40),.3*fl(t));glow(b,985,1040,300,(40,120,255),.35*fl(t,2))
    a=6*math.sin(t*9);b=deform(b,(0,560,505,1060),lambda ux,uy:(-a*np.sin(np.pi*uy)*(1-ux)*np.clip(ux*6,0,1),0*ux));b=deform(b,(575,560,1080,1060),lambda ux,uy:(a*np.sin(np.pi*uy)*ux*np.clip((1-ux)*6,0,1),0*ux))
    if q<.1:b=cv2.add(b,np.full_like(b,int(150*(1-q/.1))))
    R=random.Random(8)
    for i in range(60):
        if q<.9:x=R.uniform(0,W);y=1360-R.uniform(10,260)*q**.5+500*q*q;px(b,x//6*6,y//6*6,R.choice([6,12,18]),(150,130,176))
    return cam(b,540,900,1.12-.08*lp(q,0,2.4),0,24*math.sin(q*70)*max(0,1-q/.45))
CT=1.98
def s39(t):
    if t<CT:
        s=L_('jonas');b=s.copy();flama(b,s,845*K,555*K2,690*K2,40,t,2,9);glow(b,845*K,630*K2,300,(40,130,255),.5*fl(t)-.1)
        q=5*math.sin(t*38)*lp(t,.3,.6);b=deform(b,(0,690,520,1160),lambda ux,uy:(-8*math.sin(t*7)*np.sin(np.pi*ux)*np.sin(np.pi*uy),6*math.sin(t*6)*np.sin(np.pi*ux)*np.sin(np.pi*uy)))
        return cam(b,540,800,1.12+.14*lp(t,0,1.9),q*.5,q)
    q=t-CT;s=L_('ana');b=s.copy();flama(b,s,118*K,345*K2,528*K2,60,t,1,13);glow(b,118*K,460*K2,520,(255,130,40),.45*fl(t)-.1);b=respira(b,(260,700,660,1220),t,6,1.6)
    for h0 in (4.95,5.75):
        for dd,am in ((0,1),(.2,.6)):
            u=t-h0-dd
            if 0<=u<.45:glow(b,440,965,230,(255,190,90),.6*am*(1-u/.45))
    e=lp(q,.1,2.6);return cam(b,480,800+150*e,1.06+.6*e+.03*q)
def s40(t):
    s=L_('fechado');b=s.copy();kn=(4.2,4.8,5.4);dk=1-.25*sum(lp(t,k,k+.1) for k in kn);tocha2(b,s,t,dk)
    a=lp(t,.25,.4);b[:560]=(b[:560]*(1-(.55*a)*np.linspace(1,0,560)[:,None,None])).astype(np.uint8);cen(b,tt('COMENTE O','px700',30,CL,3),540,210,a);cen(b,tt('SEU NOME','px700',44,(255,220,120),3),540,325,a)
    for n,z,t0 in (('ANA',0,1.2),('JOÃO',1,1.45),('CAIO',0,1.75),('MARIA',1,2.0),('ELISA',0,2.3),('RAFA',1,2.55),('GABI',0,2.9),('TIAGO',1,3.15)):
        q=(t-t0)/1.0
        if 0<=q<1:cen(b,tt(n,'px700',24,AZ if z else OR,2,3),540+(300 if z else -300)*ez(q/.75),470+480*q*q,1 if q<.85 else (1-q)/.15)
    b=esc(b,dk)
    if t>5.62:b=esc(b,max(0,1-(t-5.62)/.12))
    return cam(b,540,980,1.16-.14*lp(t,0,3.5),0,tremor(t,kn,18))
SF.clear();SF.update({31:s31,32:s32,33:s33,34:s34,35:s35,36:s36,37:s37,38:s38,39:s39,40:s40});v3.D.clear();v3.D.update(D)
if __name__=='__main__':
    if sys.argv[1]=='p':
        T=[(31,.4),(31,5),(32,1.3),(32,3),(33,1),(33,4),(34,1),(34,2.6),(34,6.2),(35,1.8),(35,5),(36,.5),(36,2.6),(37,2.6),(37,3.8),(37,5.5),(38,1),(38,1.66),(38,2.4),(39,1.2),(39,3),(39,5.2),(40,2.4),(40,4.3)]
        r=np.zeros((3*560,8*310,3),np.uint8)
        for i,(k,t) in enumerate(T): y,x=divmod(i,8);r[y*560:y*560+544,x*310:x*310+306]=cv2.resize(q3(k,t),(306,544),interpolation=3)
        cv2.imwrite('p1.png',r[...,::-1]);sys.exit()
    k=int(sys.argv[1]);n=round(D[k]*FPS)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',f'v5/t{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(n):p.stdin.write(q3(k,i/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0:os.rename(f'v5/t{k}.mp4',f'v5/c{k}.mp4');print(k,n)
