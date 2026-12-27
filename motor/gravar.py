"""python motor/gravar.py episodios/ep03 -> grava so a narracao (voz/N_ok.wav + tempos.json). O video quem faz e o Claude."""
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import voz
from montar import CORES
p=sys.argv[1].rstrip('/');R=json.load(open(f'{p}/roteiro.json'));F={str(i):c['fala'] for i,c in enumerate(R['cenas'],1) if c.get('fala')};n=list(CORES)+R.get('nomes',[])
b=voz.grava(F,f'{p}/voz',n);voz.apara(F,f'{p}/voz',n);json.dump(b,open(f'{p}/voz/relatorio.json','w'),ensure_ascii=False,indent=1)
