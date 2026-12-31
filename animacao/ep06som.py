import sys,os,json
sys.argv=['x'];import ep06
from ep06 import *
import importlib.util as iu
sp=iu.spec_from_file_location('smx','/home/claude/aldranor/motor/som.py');som=iu.module_from_spec(sp);sp.loader.exec_module(som)
Z={};x=0
for k in range(1,14):Z[k]=x;x+=DU[k]
TOT=x;E=[];Aa=[];Vv=[]
def e(k,t,n,g=1):E.append((Z[k]+max(0,t),n,g))
def am(k0,k1,n,a=-.2,b=.4):Aa.append((max(0,Z[k0]+a),min(TOT,Z[k1]+DU[k1]+b),n))
# 1 tres batidas
am(1,1,'masmorra',0,.3);am(1,1,'vento');t=w(1,'bate')
for i in range(3):e(1,t+.34*i,'batida',1.1);e(1,t+.34*i+.03,'pedra',.45)
e(1,w(1,'Hoje')-.05,'suspiro',.8);e(1,w(1,'responder')-.02,'subida',.6);e(1,w(1,'responder'),'boom',1.1);e(1,w(1,'responder')+.03,'racha',.7);e(1,w(1,'responder')+.7,'coracao',.8)
# 2 a ferraria
am(2,2,'fogo',-.1,.1);e(2,.05,'tambor',.7);e(2,w(2,'contou')-.05,'espada',.35);e(2,w(2,'prato')-.1,'papel',.9);e(2,w(2,'prato'),'timbal',.4);e(2,w(2,'pão')-.1,'fogo_pega',.6);t=w(2,'risada')
e(2,w(2,'Noro',1)-.1,'tambor',.7)
for i in range(4):e(2,w(2,'Noro',1)+.2+.24*i,'tambor',.28)
e(2,w(2,'rato')-.12,'papel',.9);e(2,w(2,'rato'),'timbal',.7)
# 3 rato nao bate tres vezes
am(3,3,'masmorra',0,.2);e(3,.2,'papel',.5);t=w(3,'três')
for i in range(3):e(3,t+.30*i,'batida',1.05);e(3,t+.30*i+.02,'pedra',.4)
for i in range(4):e(3,t+.12+.09*i,'papel',.35)
e(3,w(3,'Sempre')-.1,'sino',.35);e(3,w(3,'hora'),'sino',.7);e(3,w(3,'hora'),'batida',.8);e(3,w(3,'lugar'),'batida',1.);e(3,w(3,'lugar')+.05,'boom',.5)
# 4 so uma vela
am(4,4,'vento',-.1,.2);e(4,.05,'rangido',1.);e(4,.35,'porta',.35)
for q in(.30,.72,1.14):e(4,q,'pedra',.25)
e(4,w(4,'não')-.05,'papel',.8);e(4,w(4,'arco')+.05,'espada',.6);e(4,w(4,'arco')+.05,'timbal',.6);e(4,w(4,'vela')-.05,'fogo_pega',.7)
for i in range(4):e(4,w(4,'foi')+.42*i,'pedra',.26)
e(4,w(4,'escutar'),'sussurro',1.)
# 5 som de bicho, som de gente
am(5,5,'masmorra',0,.2);e(5,w(5,'caçador'),'coracao',.7);e(5,w(5,'bicho')-.12,'papel',.8);e(5,w(5,'bicho'),'trompa',.45);e(5,w(5,'gente')-.05,'papel',.8);e(5,w(5,'raiva')-.1,'tambor',.8);e(5,w(5,'raiva')+.02,'espada',.5);e(5,w(5,'raiva')+.05,'trovao',.35)
e(5,w(5,'Aquilo')+.05,'batida',.8);e(5,w(5,'nenhum'),'batida',.95);e(5,w(5,'nenhum')+.55,'batida',.95);e(5,w(5,'dois')+.7,'suspiro',.6)
# 6 devagar
am(6,6,'masmorra',0,.2);t=w(6,'Batia');e(6,t+.02,'batida',1.1);e(6,t+.68,'batida',1.05);e(6,w(6,'Parava')-.30,'batida',.95);e(6,w(6,'Parava'),'suspiro',.8);e(6,w(6,'esperava')+.1,'coracao',.7)
for q in(w(6,'chama')+.05,w(6,'porta')-.02,w(6,'porta')+.36):e(6,q,'impacto',.55);e(6,q,'corrente',.7)
e(6,w(6,'ninguém'),'rangido',.7);e(6,w(6,'abre')+.2,'suspiro',.6)
# 7 a mao na pedra
am(7,7,'masmorra',0,.2);t=w(7,'chão');e(7,w(7,'ajoelhou'),'papel',1.);e(7,t,'impacto',.55);e(7,t+.02,'pedra',.6);t=w(7,'mão')+.12;e(7,t,'tambor',.6);e(7,t+.02,'subida',.3);e(7,t+.05,'sussurro',.9)
for i in range(5):e(7,w(7,'E')+.1+.46*i,'coracao',.8+.06*i)
# 8 uma, duas, tres
am(8,8,'masmorra',0,.1);e(8,w(8,'fechou'),'papel',.8);e(8,w(8,'mão'),'rangido',.5);e(8,w(8,'Uma')-.25,'subida',.25)
for i,q in enumerate(('Uma','Duas','Três')):
    t=w(8,q)+.04;e(8,t,'impacto',.8+.15*i);e(8,t,'batida',.6+.1*i);e(8,t+.03,'pedra',.6+.1*i)
    if i==2:e(8,t,'boom',.8);e(8,t+.03,'desaba',.4)
# 9 silencio
am(9,9,'fogo',.2,-.2);t=w(9,'sumiu');e(9,t+.05,'suspiro',1.);e(9,w(9,'Tito'),'coracao',.6);e(9,w(9,'parou')+.1,'suspiro',.6)
for i,q in enumerate((.35,1.05,1.75)):e(9,w(9,'respirar')+q,'coracao',.75+.08*i)
# 10 tres batidas de volta
am(10,10,'masmorra',.1,.3);e(10,w(10,'lá'),'sussurro',.9);e(10,w(10,'três')-.03,'subida',.5)
for i,t in enumerate((w(10,'três')+.02,w(10,'batidas')+.18,w(10,'volta')+.10)):
    e(10,t,'batida',1.15+.1*i);e(10,t,'boom',.45+.3*i);e(10,t+.03,'pedra',.5)
e(10,w(10,'volta')+.14,'racha',.8);e(10,w(10,'volta')+.4,'suspiro',.9)
# 11 a voz
am(11,11,'masmorra',0,.2);e(11,w(11,'encostou'),'papel',.7);e(11,w(11,'rosto')+.15,'pedra',.3);e(11,w(11,'ouviu')-.1,'suspiro',.6)
for q,g in((w(11,'voz')-.05,1.5),(w(11,'Rouca')-.05,1.2),(w(11,'fraca')-.05,.9),(w(11,'Voz',1)-.05,1.4)):e(11,q,'sussurro',g)
e(11,w(11,'gente'),'timbal',.6);e(11,w(11,'gente')+.1,'coracao',1.);e(11,w(11,'gente')+.85,'coracao',.9)
# 12 pai?
am(12,12,'masmorra',0,.2);e(12,w(12,'palavra')-.1,'sussurro',1.2);e(12,w(12,'esperou'),'suspiro',.6);e(12,w(12,'inteira'),'coracao',.8);e(12,w(12,'perguntar'),'coracao',.8);t=w(12,'pai');e(12,t+.02,'sussurro',1.6);e(12,t+.12,'subida',.35);e(12,t+.30,'boom',.8)
for i in range(3):e(12,t+1.0+.62*i,'coracao',1.-.12*i)
e(12,t+1.05,'suspiro',.8)
# 13 quem esta debaixo do trono?
am(13,13,'masmorra',0,0);am(13,13,'vento',0,0)
for q in('debaixo','melhores'):
    for i in range(3):e(13,w(13,q)+(.10 if q=='melhores' else 0)+.34*i,'batida',.95 if q=='debaixo' else .65)
e(13,w(13,'trono')+.1,'boom',.5);e(13,w(13,'Comenta')-.05,'tambor',.8);e(13,w(13,'palpite'),'fogo_pega',.5);e(13,DU[13]-1.05,'batida',1.2);e(13,DU[13]-1.05,'boom',.7)
VL={1:1.,2:.95,3:.95,4:.75,5:.75,6:.6,7:.7,8:.5,9:.10,10:.45,11:.5,12:.4,13:1.1}
for k in VL:Vv+=[(Z[k]+.4,VL[k]),(Z[k]+DU[k]-.4,VL[k])]
Vv=[(0,1)]+Vv
som.mistura(TOT,[(Z[k]+PRE[k],f'{EP}voz/{k}_ok.wav') for k in DU],E,Aa,'sombria',Vv,EP+'som.wav');print(TOT)
