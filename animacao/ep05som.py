import sys,os,json
sys.argv=['x'];import ep05
from ep05 import *
import importlib.util as iu
sp=iu.spec_from_file_location('smx','/home/claude/aldranor/motor/som.py');som=iu.module_from_spec(sp);sp.loader.exec_module(som)
Z={};x=0
for k in range(1,14):Z[k]=x;x+=DU[k]
TOT=x;E=[];Aa=[];Vv=[]
def e(k,t,n,g=1):E.append((Z[k]+max(0,t),n,g))
def am(k0,k1,n,a=-.2,b=.4):Aa.append((max(0,Z[k0]+a),min(TOT,Z[k1]+DU[k1]+b),n))
# 1 o muro cresce
am(1,3,'vento');t=w(1,'muro');e(1,t,'pedra',.7);t=w(1,'cresceu');e(1,t-.05,'subida',.5);e(1,t,'boom',1.);e(1,t,'desaba',.8);e(1,t+.42,'batida',.9);e(1,t+.42,'pedra',.7);t=w(1,'ninguém');e(1,t+.05,'pedra',.5);t=w(1,'pedra')
for q,g in((0,.7),(.35,.45),(.7,.25)):e(1,t+q,'pedra',g)
# 2 gancho e subida
e(2,.1,'tambor',.7);e(2,w(2,'jogou')-.1,'flecha',1.);e(2,w(2,'gancho'),'espada',1.);e(2,w(2,'gancho')+.03,'impacto',.5);e(2,w(2,'alto'),'corrente',.8)
for i in range(6):e(2,w(2,'subiu')+.37*i,'rangido',.6);e(2,w(2,'subiu')+.18+.37*i,'pedra',.18)
# 3 a janela e o grito
e(3,w(3,'janela'),'fogo_pega',.7);e(3,w(3,'janela')+.1,'coracao',.9);e(3,w(3,'gritou')-.05,'timbal',.8);e(3,w(3,'Ana'),'suspiro',.6);e(3,w(3,'Ana')+.05,'tambor',.6)
# 4 Ana
am(4,4,'fogo',-.1,.2);am(4,4,'vento',0,.2);e(4,w(4,'apareceu')-.1,'rangido',.8);e(4,w(4,'apareceu')+.2,'suspiro',.6);e(4,w(4,'abriu'),'papel',1.);e(4,w(4,'casaco'),'papel',.8)
t=w(4,'barriga')
for q in(.05,.85,1.6):e(4,t+q,'coracao',1.)
e(4,t+.55,'timbal',.35)
# 5 pai
am(5,8,'vento',0,.2);e(5,w(5,'voz')-.1,'suspiro',.6);e(5,w(5,'pai')+.02,'coracao',1.);e(5,w(5,'pai')+.75,'coracao',.8);t=w(5,'muro');e(5,t-.02,'subida',.5);e(5,t+.05,'boom',1.1);e(5,t+.05,'impacto',.9);e(5,t+.2,'desaba',.5);e(5,w(5,'meio')+.1,'pedra',.5)
# 6 o reino acorda
t=w(6,'acordou');e(6,t-.05,'sino',1.);e(6,t+.75,'sino',.7)
for i in range(8):e(6,t-.05+.085*i*2,'fogo_pega',.22)
t=w(6,'Jonas');e(6,t+.1,'papel',.7);e(6,w(6,'descer'),'flecha',.7);e(6,w(6,'descer')-.1,'rangido',.8);am(6,6,'passos',4.1,0);e(6,w(6,'Íria')-.05,'tambor',.9);e(6,w(6,'Íria')+.05,'fogo_pega',.6);e(6,w(6,'Noro')-.05,'tambor',.9);e(6,w(6,'Noro')+.05,'corrente',.7);e(6,w(6,'lado')+.15,'timbal',.8)
# 7 acusacoes
e(7,w(7,'Jonas')-.05,'papel',.7);e(7,w(7,'espião'),'timbal',.9);e(7,w(7,'espião'),'impacto',.35);e(7,w(7,'Noro')-.12,'tambor',.7);e(7,w(7,'Ana')-.05,'papel',.7);e(7,w(7,'isca'),'timbal',.9);e(7,w(7,'isca')+.05,'corrente',.8);e(7,w(7,'isca')+.7,'subida',.6)
# 8 coroa, pai, guerra
e(8,w(8,'gritaram'),'tambor',.9);e(8,w(8,'guardado'),'timbal',.6);t=w(8,'coroa');e(8,t-.2,'espada',.5);e(8,t+.12,'racha',1.);e(8,t+.12,'impacto',.8);t=w(8,'pai');e(8,t-.2,'sino',.8);e(8,t,'boom',.5);t=w(8,'guerra');e(8,t,'trovao',1.);e(8,t,'boom',1.);e(8,t+.5,'trovao',.6);am(8,8,'batalha',4.9,.1)
# 9 velas
am(9,9,'fogo');am(9,9,'masmorra',0,.2);e(9,w(9,'grito'),'sussurro',1.);e(9,w(9,'grito'),'batida',.5);e(9,w(9,'tremiam'),'sussurro',1.2);e(9,w(9,'tremiam'),'batida',.5);e(9,w(9,'tremiam')+.4,'batida',.45);e(9,w(9,'Aldrava'),'fogo_pega',.4);e(9,w(9,'Norvão'),'fogo_pega',.4);e(9,w(9,'mesmo'),'boom',1.);e(9,w(9,'mesmo')+.05,'suspiro',.9);e(9,w(9,'tempo')+.4,'sino',.5)
# 10 a corda
am(10,10,'vento');am(10,10,'floresta',0,.1);e(10,.1,'timbal',.4);e(10,w(10,'medir'),'rangido',.7);e(10,w(10,'medir')+.4,'rangido',.5);e(10,w(10,'corda'),'papel',.6);e(10,w(10,'descia'),'rangido',.6);t=w(10,'encostava');e(10,t+.05,'pedra',.8);e(10,t+.33,'pedra',.35)
# 11 um palmo
am(11,11,'vento');e(11,.1,'rangido',.7);t=w(11,'não');e(11,t-.05,'suspiro',.8);e(11,t,'timbal',.7);e(11,w(11,'palmo')-.3,'papel',.8);e(11,w(11,'palmo'),'tambor',.7);t=w(11,'muro');e(11,t-.1,'subida',.5);e(11,t+.05,'pedra',.8);t=w(11,'crescido');e(11,t,'boom',1.);e(11,t+.02,'desaba',.7);e(11,t+.35,'batida',.8);e(11,w(11,'noite')+.05,'coracao',.9);e(11,w(11,'noite')+.8,'coracao',.8)
# 12 o muro ouviu
am(12,12,'vento');am(12,12,'passos',.05,-7.1);e(12,w(12,'fresta')-.05,'impacto',.3);t=w(12,'estreita')
for i in range(3):e(12,t-.08+.17*i,'pedra',.5+.1*i)
e(12,w(12,'baixinho'),'sussurro',1.);e(12,w(12,'acho')-.1,'sussurro',1.2);t=w(12,'ouviu');e(12,t,'racha',1.);e(12,t+.02,'boom',.9);e(12,t+.4,'suspiro',.7);e(12,t+.9,'coracao',.9);e(12,t+1.4,'batida',.5)
# 13 o que faz ele descer
am(13,13,'vento',-.2,0);t=w(13,'briga');e(13,t,'batida',.7);e(13,t,'pedra',.6);t=w(13,'crescer');e(13,t,'boom',.9);e(13,t+.3,'pedra',.8);e(13,w(13,'descer'),'suspiro',.9);e(13,w(13,'descer')+.1,'pedra',.5)
for i in range(4):e(13,w(13,'descer')+.8*i,'coracao',.8)
e(13,w(13,'Comenta')-.05,'tambor',.7);e(13,w(13,'melhores'),'fogo_pega',.5);e(13,w(13,'melhores')+.02,'tambor',.7)
VL={1:1.,2:1.05,3:.9,4:.6,5:.75,6:1.05,7:1.1,8:1.2,9:.85,10:.7,11:.85,12:.65,13:1.15}
for k in VL:Vv+=[(Z[k]+.4,VL[k]),(Z[k]+DU[k]-.4,VL[k])]
Vv=[(0,1)]+Vv
som.mistura(TOT,[(Z[k]+PRE[k],f'{EP}voz/{k}_ok.wav') for k in DU],E,Aa,'sombria',Vv,EP+'som.wav');print(TOT)
