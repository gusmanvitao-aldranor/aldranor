import sys,os,json
sys.argv=['x'];import e3
from e3 import *
import importlib.util as iu
sp=iu.spec_from_file_location('smx','/home/claude/aldranor/motor/som.py');som=iu.module_from_spec(sp);sp.loader.exec_module(som)
Z={};x=0
for k in range(1,14):Z[k]=x;x+=DU[k]
TOT=x;E=[];Aa=[];Vv=[]
def e(k,t,n,g=1):E.append((Z[k]+max(0,t),n,g))
def am(k0,k1,n,a=-.2,b=.4):Aa.append((max(0,Z[k0]+a),min(TOT,Z[k1]+DU[k1]+b),n))
am(1,2,'vento')
for i,p in enumerate(('quebrou','três','marretas')):e(1,w(1,p),'impacto',.75+.15*i);e(1,w(1,p)+.40,'pedra',.35)
e(1,w(1,'risco')-.1,'espada',.45);e(1,w(1,'risco')+.1,'boom',.7)
e(2,.05,'tambor',.9);e(2,w(2,'inverno'),'sino',.9);e(2,w(2,'começou'),'suspiro',.6);e(2,w(2,'congelar'),'racha',.45)
am(3,3,'fogo');am(3,3,'vento');e(3,.1,'tambor',.8);e(3,w(3,'não'),'rangido',1.1);e(3,w(3,'machado')+.2,'rangido',.9);e(3,w(3,'lenha')+.15,'timbal',.7);e(3,w(3,'lenha')+.3,'suspiro',.5)
am(4,4,'vento');e(4,.1,'tambor',.8);e(4,w(4,'ferro'),'espada',.7);e(4,w(4,'ferro')+.2,'corrente',.5);e(4,w(4,'acender'),'fogo_pega',.45);e(4,w(4,'forja')+.1,'suspiro',.6)
am(5,5,'vento');e(5,w(5,'ajuda'),'papel',.8);e(5,w(5,'Íria')-.05,'tambor',.9);e(5,w(5,'congelar'),'racha',.35);e(5,w(5,'Noro')-.05,'tambor',.9);e(5,w(5,'mesma'),'racha',.35)
am(6,7,'vento');am(6,6,'passos',-.1,-5.);e(6,w(6,'saiu'),'corrente',.35)
for q in(w(6,'passou')+.42,w(6,'cada')+.12,w(6,'pedra')+.4,w(6,'até')+.3):e(6,q,'pedra',.35)
e(6,w(6,'fresta'),'pedra',.9);e(6,w(6,'fresta')+.05,'timbal',.8)
e(7,w(7,'rosto'),'suspiro',.4)
for q in(.02,.92,1.82):e(7,w(7,'olho')+q,'coracao',.9)
e(7,w(7,'olho')-.02,'timbal',.8)
am(8,8,'vento');e(8,w(8,'brasa')-.25,'papel',.6);e(8,w(8,'brasa'),'sussurro',.8);e(8,w(8,'machado')-.15,'papel',.6);e(8,w(8,'machado'),'sussurro',.8);am(8,8,'passos',4.5,-.5);e(8,w(8,'traidores'),'boom',1.)
am(9,9,'fogo');e(9,w(9,'brasa')-.1,'fogo_pega',.9);e(9,w(9,'machado')+.1,'espada',.8)
for q in(w(9,'mãos')-.05,w(9,'mãos')+.75,w(9,'soltaram')+.85):e(9,q,'coracao',.9)
am(10,10,'fogo',1.6);am(10,10,'multidao',2.6);am(10,10,'vento');t=w(10,'acendeu');e(10,t,'fogo_pega',1.2);e(10,t,'tambor',.7);t=w(10,'cresceu');e(10,t,'fogo_pega',1.3);e(10,t,'tambor',.8);e(10,w(10,'ninguém'),'sino',.45)
am(11,11,'vento');e(11,w(11,'martelo'),'pedra',.9);e(11,w(11,'ferro'),'espada',.5);e(11,w(11,'mão'),'batida',.5);e(11,w(11,'Aquele'),'papel',.7);e(11,w(11,'nenhuma')-.05,'timbal',.9);e(11,w(11,'nenhuma')+.3,'suspiro',.6)
am(12,13,'vento',-.2,0);e(12,w(12,'jurava'),'tambor',.8);e(12,w(12,'jurava',1),'tambor',.8);t=w(12,'ninguém');e(12,t-.05,'racha',1.);e(12,t,'boom',1.);e(12,t+.5,'trovao',.7)
am(13,13,'passos',-.1,-6.1);t=w(13,'veio');e(13,t-.1,'boom',.9);e(13,t+.05,'trovao',.8);e(13,w(13,'Comenta')-.05,'boom',.6);e(13,w(13,'melhores'),'tambor',.7)
VL={1:1,2:1.05,3:.9,4:.85,5:.95,6:.75,7:.45,8:.65,9:.85,10:1.15,11:.6,12:1.05,13:1.2}
for k in VL:Vv+=[(Z[k]+.4,VL[k]),(Z[k]+DU[k]-.4,VL[k])]
Vv=[(0,1)]+Vv
som.mistura(TOT,[(Z[k]+PRE[k],f'{EP}voz/{k}_ok.wav') for k in DU],E,Aa,'tensa',Vv,EP+'som.wav');print(TOT)
