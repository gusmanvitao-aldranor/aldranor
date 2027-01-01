import sys,os,json
sys.argv=['x'];import ep07
from ep07 import *
import importlib.util as iu
sp=iu.spec_from_file_location('smx','/home/claude/aldranor/motor/som.py');som=iu.module_from_spec(sp);sp.loader.exec_module(som)
Z={};x=0
for k in range(1,14):Z[k]=x;x+=DU[k]
TOT=x;E=[];Aa=[];Vv=[]
def e(k,t,n,g=1):E.append((Z[k]+max(0,t),n,g))
def am(k0,k1,n,a=-.2,b=.4):Aa.append((max(0,Z[k0]+a),min(TOT,Z[k1]+DU[k1]+b),n))
def amt(k,t0,t1,n):Aa.append((max(0,Z[k]+t0),min(TOT,Z[k]+t1),n))
# 1 a mentira
am(1,1,'masmorra',0,.2);e(1,w(1,'voz')-.05,'sussurro',1.3);e(1,w(1,'pergunta')-.1,'subida',.4);e(1,w(1,'pergunta'),'sussurro',1.);e(1,w(1,'Tito'),'coracao',.7)
t=w(1,'mentira');e(1,t-.02,'boom',1.15);e(1,t,'racha',.6);e(1,t+.55,'coracao',.9);e(1,t+1.1,'coracao',.7)
# 2 corre na neve, acorda o Noro
tf=w(2,'acordar')-.18;amt(2,-.1,DU[2]+.1,'vento');e(2,w(2,'voz'),'sussurro',.8);t=w(2,'correu')-.25;n=0
while t<tf-.05:e(2,t,'pedra',.30 if n%2 else .36);t+=.209;n+=1
e(2,w(2,'correu')-.1,'papel',.9);e(2,tf,'porta',.9);e(2,tf+.02,'impacto',.6);e(2,w(2,'acordar')+.1,'suspiro',.8);amt(2,tf,DU[2]+.1,'fogo');e(2,w(2,'Tem')-.05,'tambor',.5);e(2,w(2,'presa')-.05,'timbal',.8);e(2,w(2,'embaixo'),'boom',.5)
# 3 Noro nao riu
am(3,3,'fogo',-.1,.1);e(3,w(3,'não'),'tambor',.45);e(3,w(3,'riu')+.1,'suspiro',.5);amt(3,w(3,'vento')-.5,w(3,'proibiu')+.4,'vento');e(3,w(3,'vento')-.3,'suspiro',.6);t=w(3,'proibiu');e(3,t-.14,'papel',1.);e(3,t+.02,'impacto',.7);e(3,t+.02,'timbal',.8);e(3,w(3,'salão'),'tambor',.4)
# 4 ele voltou
cA=w(4,'Na')-.15;amt(4,-.1,cA,'fogo');amt(4,cA,DU[4]+.3,'vento');e(4,w(4,'prometeu'),'suspiro',.5);e(4,cA,'papel',.9);e(4,cA+.1,'sino',.4);ti=w(4,'ele')-.75;t=ti
while t<w(4,'voltou')+.4:e(4,t,'pedra',.28);t+=.349
e(4,w(4,'voltou')-.02,'boom',.7);e(4,w(4,'voltou')+.05,'rangido',.9);e(4,w(4,'voltou')+1.,'sussurro',.5)
# 5 tres batidas e a resposta
am(5,5,'masmorra',0,.2);t3=w(5,'três')
for i in range(3):t=t3+.34*i;e(5,t,'batida',1.1+.06*i);e(5,t,'impacto',.5);e(5,t+.03,'pedra',.5)
e(5,w(5,'respondeu')-.05,'subida',.5);e(5,w(5,'pai')-.05,'sussurro',1.6);e(5,w(5,'pai')+.03,'boom',.45);e(5,w(5,'você')-.05,'sussurro',1.3);e(5,w(5,'você')+.4,'coracao',.9)
# 6 qual e o seu nome
am(6,6,'masmorra',0,.2);amt(6,0,w(6,'Ninguém'),'fogo')
for q in(0,.28):e(6,w(6,'amigo')+q,'tambor',.35)
t=w(6,'nome');e(6,t-.15,'papel',.6)
for i in range(5):e(6,t+.86+.11*i,'pedra',.28+.03*i)
e(6,w(6,'Ninguém'),'suspiro',.8);e(6,w(6,'respondeu')+.4,'coracao',.7);e(6,w(6,'respondeu')+1.1,'coracao',.7)
# 7 o pai
am(7,7,'masmorra',0,.2);e(7,w(7,'voz')-.1,'sussurro',1.1);e(7,w(7,'pai'),'papel',.6);e(7,w(7,'toda'),'sino',.25);e(7,w(7,'noite'),'sino',.3)
for i,t in enumerate([w(7,'três')+.32*i for i in range(3)]+[w(7,'eu')-.04,w(7,'estou')+.12,w(7,'aqui')+.20]):e(7,t,'batida',1.1);e(7,t,'boom',.3+.05*i);e(7,t+.03,'pedra',.35)
e(7,w(7,'aqui')+.45,'coracao',.7)
# 8 contou nos dedos
am(8,8,'masmorra',0,.1);e(8,w(8,'uma'),'sino',.5);e(8,w(8,'veio')-.3,'suspiro',.8);e(8,w(8,'mais'),'tambor',.8);tc=w(8,'contou')
for i,q in enumerate((-.02,.18,.63,1.08)):e(8,tc+q,'pedra',.35+.05*i);e(8,tc+q,'tambor',.2+.08*i)
t=w(8,'gelou');e(8,t-.02,'racha',.8);e(8,t,'boom',.9);e(8,t+.05,'suspiro',.9);e(8,t+.6,'coracao',1.);e(8,t+1.15,'coracao',.9)
# 9 o rei
am(9,9,'vento',.1,.1);e(9,.1,'sino',.8);e(9,w(9,'noite'),'sino',.45);t=w(9,'morreu');e(9,t+.02,'suspiro',1.1);e(9,t+.06,'boom',1.);e(9,t+.9,'sino',.7);e(9,t+1.1,'coracao',.5)
# 10 cade o meu pai
am(10,10,'masmorra',0,.2);amt(10,0,w(10,'apagou')+.1,'fogo')
for q,g in((w(10,'voz'),1.1),(w(10,'cadê'),1.5),(w(10,'meu'),1.),(w(10,'pai'),1.6)):e(10,q-.05,'sussurro',g)
e(10,w(10,'pai')+.3,'coracao',.9);t=w(10,'apagou');e(10,t+.02,'suspiro',1.2);e(10,t+.10,'tambor',.9);e(10,t+.8,'coracao',.9);e(10,t+1.4,'coracao',.8)
# 11 a mentira dita
am(11,11,'masmorra',0,.2);e(11,w(11,'abriu'),'suspiro',.6);e(11,w(11,'verdade')-.1,'papel',.5);e(11,w(11,'verdade')+.2,'coracao',1.);e(11,w(11,'Não')-.05,'tambor',.8);e(11,w(11,'conseguiu'),'suspiro',.7);e(11,w(11,'viajando')-.12,'papel',.6);e(11,w(11,'viajando'),'timbal',.6);e(11,w(11,'volta'),'tambor',.5);e(11,w(11,'volta')+.55,'coracao',.9)
# 12 a vela acende
am(12,12,'masmorra',0,.2);e(12,w(12,'embaixo'),'pedra',.3)
for i,q in enumerate((w(12,'riu'),w(12,'baixinho')+.05,w(12,'feliz'))):e(12,q-.04,'sussurro',1.-.15*i)
t=w(12,'acendeu');e(12,w(12,'apagada')-.2,'subida',.7);e(12,t,'fogo_pega',1.2);e(12,t+.02,'impacto',.4);amt(12,t,DU[12]+.2,'fogo');e(12,t+.2,'suspiro',.7);e(12,w(12,'sozinha'),'sino',.5);e(12,w(12,'sozinha')+.9,'coracao',.7)
# 13 verdade ou mentira
am(13,13,'masmorra',0,0);am(13,13,'vento',0,0);e(13,w(13,'verdade')-.05,'timbal',.6);e(13,w(13,'mentira')-.05,'timbal',.8);e(13,w(13,'mentira'),'batida',.7);e(13,w(13,'Comenta')-.05,'tambor',.8);e(13,w(13,'melhores'),'fogo_pega',.4)
for i,q in enumerate((1.15,.85,.55)):e(13,DU[13]-q,'batida',1.1);e(13,DU[13]-q,'boom',.25+.15*i)
VL={1:.9,2:1.05,3:.8,4:.85,5:.6,6:.45,7:.6,8:.5,9:.30,10:.35,11:.45,12:.5,13:1.05}
for k in VL:Vv+=[(Z[k]+.4,VL[k]),(Z[k]+DU[k]-.4,VL[k])]
Vv=[(0,1)]+Vv
som.mistura(TOT,[(Z[k]+PRE[k],f'{EP}voz/{k}_ok.wav') for k in DU],E,Aa,'sombria',Vv,EP+'som.wav');print(TOT)
