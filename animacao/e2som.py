import sys,os,json,importlib
sys.argv=['x'];import e2
from e2 import *
sys.path.insert(0,'/home/claude/aldranor/motor');sys.modules.pop('som',None)
import importlib.util as iu
sp=iu.spec_from_file_location('smx','/home/claude/aldranor/motor/som.py');som=iu.module_from_spec(sp);sp.loader.exec_module(som)
Z={};x=0
for k in range(1,14):Z[k]=x;x+=DU[k]
TOT=x;E=[];Aa=[];Vv=[]
def e(k,t,n,g=1):E.append((Z[k]+max(0,t),n,g))
def am(k0,k1,n,a=-.2,b=.4):Aa.append((max(0,Z[k0]+a),min(TOT,Z[k1]+DU[k1]+b),n))
am(1,2,'vento');am(1,1,'passos');e(1,.05,'sino',.8);t=w(1,'letra');e(1,t,'racha');e(1,t,'boom',.8)
e(2,.1,'tambor',.9);e(2,w(2,'morreu'),'suspiro',.6);e(2,w(2,'Íria')-.05,'tambor');e(2,w(2,'Íria'),'fogo_pega',.7);e(2,w(2,'Noro')-.05,'tambor');e(2,w(2,'Noro'),'portao',.4);am(2,2,'fogo')
am(3,3,'vento');t=w(3,'guerra')
for i in range(6):e(3,t+.18*i,'suspiro' if i==0 else 'papel',.5)
for i in range(6):e(3,w(3,'seis')-.35+.11*i,'tambor',.35+.05*i)
e(3,w(3,'vazias'),'rangido')
am(4,4,'floresta');am(4,4,'passos');e(4,w(4,'gente')-.1,'trompa',.9)
am(5,6,'multidao');am(5,5,'fogo');e(5,.1,'porta',.35);e(5,w(5,'Runa')-.05,'pedra',.5);e(5,w(5,'E')-.05,'papel');t=w(5,'qual');e(5,t,'tambor',1.1);e(5,t+.1,'papel',.8)
am(6,6,'passos');e(6,w(6,'Aldrava'),'tambor',.9);e(6,w(6,'Aldrava'),'fogo_pega',.5);e(6,w(6,'Norvão'),'tambor',.9);e(6,w(6,'Norvão'),'corrente',.8);e(6,w(6,'Ninguém')-.05,'boom',.7)
am(7,8,'vento');e(7,.4,'coracao',.5);e(7,w(7,'Ana'),'timbal',.6);e(7,w(7,'Jonas'),'timbal',.7);am(7,7,'fogo')
e(8,w(8,'Bento')-.05,'tambor',.7);e(8,w(8,'Runa')-.05,'tambor',.7);e(8,w(8,'sim'),'coracao',.6);e(8,w(8,'Nenhum'),'sino',1.);e(8,w(8,'Nenhum')+.3,'suspiro',.7)
am(9,10,'vento');t=w(9,'caiu');e(9,.1,'sino',.7);e(9,t-.5,'corrente',1.2);e(9,t,'porta',1.3);e(9,t,'boom',1.1);e(9,t+.5,'corrente',.7)
for q in(.35,.95,1.55):e(10,q,'corrente',.9)
for q in(w(10,'derrubar'),w(10,'derrubar')+.45):e(10,q,'pedra',.8)
e(10,w(10,'muro'),'impacto',1.);e(10,w(10,'muro'),'desaba',.5)
am(11,11,'fogo');h=w(11,'barriga')
for i in range(3):e(11,h+.85*i,'coracao',.9)
e(11,w(11,'sabia'),'suspiro',.5)
am(12,12,'masmorra');am(12,12,'chuva')
for i,q in enumerate((.25,.75,1.25)):e(12,q,'batida',.85+.1*i)
e(12,w(12,'pararam'),'suspiro',.5);e(12,w(12,'escutando')-.1,'trovao',.5);e(12,w(12,'escutando')+.1,'sussurro',1.2)
am(13,13,'vento',-.2,0)
for q in(.1,.5):e(13,w(13,'Jonas')+q,'pedra',.5)
e(13,w(13,'Comenta')-.05,'boom',.8);e(13,w(13,'melhores'),'tambor',.7)
VL={1:1,2:.95,3:.8,4:1,5:.95,6:.95,7:.75,8:.8,9:.4,10:1.15,11:.6,12:.3,13:1.2}
for k in VL:Vv+=[(Z[k]+.4,VL[k]),(Z[k]+DU[k]-.4,VL[k])]
Vv=[(0,1)]+[v for v in Vv]
som.mistura(TOT,[(Z[k]+PRE[k],f'/home/claude/ep2m/voz/{k}_ok.wav') for k in DU],E,Aa,'cordas',Vv,'/home/claude/ep2m/som.wav');print(TOT)
