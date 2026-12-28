"""Gera as imagens do perfil (assets/). Uso: python animacao/gerar.py [caminho] [estoque] [ferramentas]

Só precisa de Python, Pillow e numpy. Tudo é desenhado em 282 px de largura e ampliado 3 vezes, sem suavizar.
Para atualizar os números, edite PAV (parque.py), MESES e TOTAIS (estoque.py).
Antes de gravar, cada quadro do personagem passa pelas provas de provas.py: se um só falhar, nada é gravado.
Fumaça: efeito "poof" da pixelfx (github.com/patch-gg/pixelfx, licença MIT).
"""
import sys
from concurrent.futures import ProcessPoolExecutor

def faz(nome):
    if nome == 'ferramentas': import ferramentas; return ferramentas.grava()
    from base import salva
    from provas import tudo
    from heroi import COR
    import caminho, estoque
    if tudo(nome): raise SystemExit(f'{nome}: há erros de animação, nada foi gravado')
    salva(nome, {'caminho': caminho, 'estoque': estoque}[nome].quadros(), reserva={c[:3] for c in COR.values()})
if __name__ == '__main__':
    pedidos = sys.argv[1:] or ['caminho', 'estoque', 'ferramentas']
    with ProcessPoolExecutor(len(pedidos)) as grupo: list(grupo.map(faz, pedidos))
