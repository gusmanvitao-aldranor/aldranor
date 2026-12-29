import sys,os,json
sys.argv=['x'];import ep04
from ep04 import *
import importlib.util as iu
sp=iu.spec_from_file_location('smx','/home/claude/aldranor/motor/som.py');som=iu.module_from_spec(sp);sp.loader.exec_module(som)
Z={};x=0
for k in range(1,14):Z[k]=x;x+=DU[k]
TOT=x;E=[];Aa=[];Vv=[]
def e(k,t,n,g=1):E.append((Z[k]+max(0,t),n,g))
def am(k0,k1,n,a=-.2,b=.4):Aa.append((max(0,Z[k0]+a),min(TOT,Z[k1]+DU[k1]+b),n))
am(1,2,'masmorra');e(1,.08,'batida',1.);e(1,w(1,'guerra'),'suspiro',.4);e(1,w(1,'Então'),'subida',.5);t=w(1,'prato');e(1,t,'batida',.9);e(1,t+.02,'boom',.7);e(1,t+.12,'pedra',.6);e(1,t+.42,'batida',.7);e(1,t+.55,'pedra',.45)
e(2,.05,'batida',.8);t=w(2,'Três')
for i in range(3):e(2,t+.46*i,'batida',.95+.1*i);e(2,t+.46*i+.33,'pedra',.35)
e(2,w(2,'mesma')+.05,'batida',.9);e(2,w(2,'mesma')+.4,'pedra',.35)
am(3,4,'vento');am(3,3,'fogo');e(3,w(3,'Íria')-.05,'tambor',.8);e(3,w(3,'Noro')-.05,'papel',.7);e(3,w(3,'cavando'),'pedra',.4);e(3,w(3,'Noro',1)-.1,'tambor',.85);e(3,w(3,'Íria',1)-.05,'papel',.7);e(3,w(3,'Íria',1)+.25,'pedra',.4)
for q,g in((w(3,'coragem'),1.),(w(3,'entrar'),.9),(w(3,'entrar')+.42,.9)):e(3,q,'batida',g);e(3,q+.03,'corrente',.6)
am(4,4,'passos',-.1,-2.4);e(4,.1,'tambor',.7);e(4,w(4,'caçador')-.05,'espada',.4);e(4,w(4,'barulho'),'batida',.8);e(4,w(4,'barulho')+.34,'batida',.7);e(4,w(4,'Vai')-.05,'papel',.7);e(4,w(4,'atrás'),'espada',.8);e(4,w(4,'atrás'),'timbal',.8);am(4,4,'passos',4.4,0)
am(5,10,'masmorra');am(5,5,'passos',.2,-2.5);e(5,.12,'rangido',1.1);e(5,w(5,'procurando'),'sussurro',.6);e(5,w(5,'Não')-.1,'suspiro',.5);e(5,w(5,'nenhum'),'boom',.9)
e(6,w(6,'pegadas'),'timbal',.6);e(6,w(6,'alguém')-.1,'sussurro',1.)
t0,t1=w(6,'alguém'),w(6,'trono')
for i in range(6):e(6,t0+(t1-t0)*i/6,'pedra',.30-.02*i)
t0=w(6,'voltava')
for i in range(5):e(6,t0+.14*i,'pedra',.20+.03*i)
e(6,w(6,'Muitas'),'timbal',.8);e(6,w(6,'Muitas')+.1,'sussurro',.9)
e(7,w(7,'prato'),'pedra',.6);e(7,w(7,'vazio')+.1,'batida',.35);e(7,w(7,'lado'),'papel',.6);e(7,w(7,'farelo'),'timbal',.4);e(7,w(7,'farelo')+.35,'papel',.4)
for i in range(3):e(7,w(7,'macio')+.02+.42*i,'papel',.35)
e(7,w(7,'macio')+.05,'coracao',.9);e(7,w(7,'macio')+.95,'coracao',.8)
e(8,w(8,'prato')-.05,'timbal',.6);e(8,w(8,'rachadura')-.05,'batida',.6);e(8,w(8,'rachadura'),'sussurro',.9);t=w(8,'entendeu');e(8,t-.05,'boom',.7);e(8,t+.05,'suspiro',.8)
for i in range(3):e(8,t+.05+.75*i,'coracao',.9)
t=w(9,'batia')
for q,g in((t,.55),(t+.22,.45),(w(9,'embaixo'),.65),(w(9,'embaixo')+.22,.5)):e(9,q,'batida',g)
e(9,w(9,'vivo')-.05,'subida',.6);t=w(9,'vivo');e(9,t+.04,'batida',1.1);e(9,t+.04,'boom',1.1);e(9,t+.1,'desaba',.5)
for q in(1.,1.22,2.,2.22):e(9,t+q,'batida',.45)
e(9,w(9,'comida'),'pedra',.4)
t=w(10,'passos')
for i in range(12):
    if t+.05+.24*i<w(10,'sumiu')+.1:e(10,t+.05+.24*i,'pedra',.5 if i<5 else .7)
e(10,t,'coracao',.9);e(10,w(10,'sombra')-.05,'papel',.9);e(10,w(10,'sumiu')-.1,'subida',.7);e(10,w(10,'sumiu')+.05,'porta',.8)
am(11,11,'vento');am(11,11,'passos',.1,-4.6);e(11,.1,'impacto',.6);e(11,w(11,'Só')-.12,'timbal',.7);e(11,w(11,'pão'),'papel',.6);e(11,w(11,'quente')+.05,'coracao',.9);e(11,w(11,'quente')+.8,'coracao',.8)
am(12,12,'vento',-.1,-6.2);e(12,.1,'sussurro',1.);e(12,w(12,'antigo'),'sino',.6)
for i in range(6):e(12,w(12,'seis')-.55+.17*i,'tambor',.45+.07*i)
e(12,w(12,'guerra'),'trovao',.35);e(12,w(12,'Tito')-.1,'papel',.8);e(12,w(12,'Tito'),'tambor',.8);e(12,w(12,'Faltam')-.05,'papel',.6);e(12,w(12,'cinco'),'boom',1.1);e(12,w(12,'cinco')+.05,'sino',.7)
am(13,13,'vento',-.2,0);am(13,13,'passos',-.1,-6.2);t=w(13,'pão');e(13,t,'boom',.8);e(13,t+.1,'suspiro',.6)
for q in(.8,1.6):e(13,t+q,'batida',.35)
e(13,w(13,'Comenta')-.05,'tambor',.7);e(13,w(13,'melhores'),'fogo_pega',.5);e(13,w(13,'melhores')+.02,'tambor',.7)
VL={1:.9,2:1.,3:.95,4:1.1,5:.75,6:.85,7:.6,8:.5,9:1.05,10:.9,11:.7,12:1.,13:1.15}
for k in VL:Vv+=[(Z[k]+.4,VL[k]),(Z[k]+DU[k]-.4,VL[k])]
Vv=[(0,1)]+Vv
som.mistura(TOT,[(Z[k]+PRE[k],f'{EP}voz/{k}_ok.wav') for k in DU],E,Aa,'sombria',Vv,EP+'som.wav');print(TOT)
