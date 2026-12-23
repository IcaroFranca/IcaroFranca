"""Provas da animação: todo quadro do personagem tem de passar em todas, ou nada é gravado.

Uso: python animacao/provas.py
"""
import math
from PIL import Image
from ator import desenha, tela, PERNA
from heroi import ALCANCE_BRACO, ALCANCE_PERNA, Folha

SALTO = dict(maoD=8, maoE=8, tornozeloD=9, tornozeloE=9, cabeca=4.5, ombroD=5, ombroE=5, cotoveloD=6, cotoveloE=6)     # quanto cada parte pode andar de um quadro para o outro, em pixels
def prova(q, nome='', moveis=()):
    """q: quadros de um Ator. moveis: x, y, largura, fundo e nome do que não pode ser atravessado. Devolve a lista de erros."""
    E, J, ims = [], [], []
    for f in q: d = {}; corpo, maos, *_ = desenha(f, d); J.append(d); ims.append(corpo if maos is None else Image.alpha_composite(corpo, maos))
    for k, f in enumerate(q):
        d, im, ant = J[k], ims[k], q[k - 1] if k else None
        for m in 'DE':
            if ant and f['alto'][m] == ant['alto'][m] == 0 and f['pes'][m] != ant['pes'][m]: E.append((k, 'pé deslizou', m))
            for a, b, lim, parte in (('quadril', 'tornozelo', ALCANCE_PERNA, 'perna'), ('ombro', 'mao', ALCANCE_BRACO, 'braço')):
                n = math.dist(d[a + m], d[b + m]); n > lim and E.append((k, parte + ' esticou demais', m, round(n, 1)))
            n = math.dist(d['ombro' + m], d['cotovelo' + m]) + math.dist(d['cotovelo' + m], d['mao' + m]); n > 13 and E.append((k, 'braço cresceu', m, round(n, 1)))
            if not f['ar'] and d['tornozelo' + m][1] < d['quadril' + m][1] - 1: E.append((k, 'perna deitou', m))
            for x, y, w, h, movel in moveis:
                if f['alto'][m] == 0 and x - 1 < f['pes'][m][0] < x + w + 1 and y - 1 < f['pes'][m][1] < y + h + 1: E.append((k, 'pisou em', movel))
        if f.get('anda') and k > 6 and all(g.get('anda') for g in q[k - 6:k]):          # a cabeça não quica: sobe e desce pouco em um passo inteiro
            ys = [J[i]['cabeca'][1] for i in range(k - 6, k + 1)]; max(ys) - min(ys) > 2 and E.append((k, 'cabeça quicou', max(ys) - min(ys)))
        if ant:
            v0, v1 = ant['p']['vista'], f['p']['vista']
            for j, lim in SALTO.items():
                n = math.dist(d[j], J[k - 1][j])
                if n > lim and (v0 == v1 or j == 'cabeca'): E.append((k, 'saltou', j, round(n, 1)))
            if v0 + v1 in ('TE', 'ET'): E.append((k, 'virou sem passar de frente'))
        if pedacos(im.getchannel('A')) != 1: E.append((k, 'tem pedaço solto'))
        a, b, c, e = im.getbbox()
        if min(a, b) < 1 or max(c, e) > Folha.T - 1: E.append((k, 'foi cortado na borda'))
        if f['alto']['D'] and f['alto']['E'] and not f['ar']: E.append((k, 'flutuou'))
        if k > 1 and im.tobytes() == ims[k - 2].tobytes() != ims[k - 1].tobytes() and ant['p']['olhos'] != 'fecha': E.append((k, 'tremeu: A, B, A'))
    print(f'{nome}: {len(q)} quadros, {len(E)} erros'); [print('  ', *e) for e in E[:30]]; return E
def toca(a, marca, mao, x, y, z):
    """A palma está encostada no ponto (x, y, z) do mundo no quadro da marca?"""
    q = a.q[a.marcas[marca]]; X, Y = tela(q['x'], q['y']); mx, my = q['p']['mao' + mao]; dx, dy = X + mx - (x - y), Y + my + 2.5 - PERNA - ((x + y) / 2 - z + 2); ok = abs(dx) <= 1 and abs(dy) <= 1.5
    print(f"  mão {'no lugar' if ok else 'FORA do lugar'} em '{marca}'"); return [] if ok else [(marca, 'mão fora do lugar', dx, dy)]
def pedacos(a):
    """Quantos grupos de pixels separados a figura tem."""
    w, h = a.size; px = a.load(); soltos = {(x, y) for y in range(h) for x in range(w) if px[x, y]}; n = 0
    while soltos:
        n += 1; pilha = [soltos.pop()]
        while pilha:
            u, v = pilha.pop()
            for c in ((u + i, v + j) for i in (-1, 0, 1) for j in (-1, 0, 1)):
                if c in soltos: soltos.remove(c); pilha.append(c)
    return n
def tudo(nome=None):
    """Passa as provas no filme e no estoque. Devolve os erros."""
    import caminho, estoque, roteiro
    E = []
    if nome in (None, 'caminho'): a = roteiro.filme(); x, y, w, d, h = roteiro.BOTAO; E += prova(a.q, 'caminho', caminho.obstaculos()) + toca(a, 'aperta', 'E', x + w / 2, y + d / 2, 3 + h) + prova(caminho.ator_da_capa().q, 'capa')
    if nome in (None, 'estoque'): E += prova(estoque.roteiro().q, 'estoque')
    return E
if __name__ == '__main__': raise SystemExit(1 if tudo() else 0)
