# Aldranor

Série **Aldranor**, um reino partido em dois.

Cada episódio é uma pasta em `episodios/`. O GitHub grava a narração; a animação é feita pelo Claude, cena por cena, com o que está em `animacao/`. Ver `ROTINA.md`.

## Roteiro

Cada cena aceita:

- `img`: imagem dentro de `artes/`
- `fala`: o que o narrador diz (letra J sozinha é lida "jota")
- `mov`: `aproxima`, `afasta`, `sobe`, `desce`, `esquerda`, `direita`, `parado`; `foco`: ponto da imagem, de 0 a 1
- `efeitos`: `chuva`, `brasas`, `neve`, `poeira`, `neblina`, `escuro`, `sem_fogo`
- `golpes`: `tremor`, `clarao`, `apaga`, com `em` sendo uma palavra da fala ou um segundo
- `sons`: ver a lista `EF` em `motor/som.py`, com `em` igual ao de cima
- `ambientes`: ver a lista `AMB` em `motor/som.py`
- `titulo`: `{"linhas": [["EPISÓDIO", 30], ["3", 56]]}`
- `antes`, `depois`: segundos de respiro; `volume`: volume da música; `saida`: `preto`

Músicas: `cordas`, `tensa`, `sombria`. Conferir sem montar: `python motor/montar.py episodios/ep03 --confere`

Nenhuma senha ou chave fica neste repositório. A origem dos sons está em `motor/sons/ORIGEM.md`.
