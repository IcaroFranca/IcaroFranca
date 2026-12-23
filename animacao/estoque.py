"""O estoque: contribuições de cada mês em caixas. Ele empurra o carrinho e as caixas saltam para os paletes."""
import math
from PIL import Image
from iso import Iso, rgb, tom, CONTORNO
from base import *
from ator import Ator, desenha, SOLTA
from parque import COR
from caminho import mosaico, MOSAICO

MESES = [22, 8, 46, 6, 0, 51, 108, 201, 132, 427, 1113, 1151]; TOTAIS = ('3.265', '2.683', '591'); UNID = 25      # uma caixa = 25 contribuições
W, H, OX, OY, PASSO, FAIXA = 282, 228, 54, 58, 18, 78                      # FAIXA: a linha (y) por onde ele anda
CAIXAS = [math.ceil(m / UNID - .1) for m in MESES]; VOO = 13; MAOS = ((7, -8), (15, -12))
parada = lambda i: PASSO * i + 14                                           # onde ele fica quando o carrinho está na frente do mês i

def roteiro():
    a = Ator(-26, FAIXA, 'T', sobre='DE', maoD=MAOS[0], maoE=MAOS[1], cotD=(-1, 2), cotE=(0, 1), incl=2); M = a.marcas
    a.anda((parada(9), FAIXA), vmax=2, maos=MAOS); x = [q['x'] for q in a.q]
    for i in range(9): M[i] = next(k for k, v in enumerate(x) if v >= parada(i) - 8)
    # outubro: o carrinho estremece e as caixas jorram; ele leva um susto
    M[9] = len(a.q) + 6; a.atua(6, incl=[(4, 1)], olhos=[(3, 'baixo')], boca=[(3, 'serio')])
    a.atua(3, corpo=[(3, (0, 2))], alt=[(3, -1)], olhos=[(1, 'fecha')], cabelo=[(2, (0, 1))]); a.p.update(sobre='', cotD=None, cotE=None, mD='aberta', mE='aberta')
    a.atua(16, corpo=[(3, (0, -1), 'freia'), (10, (0, -1)), (14, (0, 0))], alt=[(3, 1), (10, 1), (14, 0)], incl=[(3, -3, 'freia'), (10, -2), (16, 0)], maoD=[(1, (2, -9), 'reta'), (5, (-12, -19), 'freia'), (10, (-12, -20)), (16, (-7, -6))], maoE=[(4, (15, -23), 'freia'), (10, (15, -24)), (16, (12, -9))], olhos=[(1, 'susto'), (12, 'aberto')], boca=[(1, 'oh'), (12, 'leve')], cabelo=[(2, (0, 0)), (4, (0, -1)), (7, (0, 0))], mD=[(12, 'punho')], mE=[(12, 'punho')], fD=[(2, 'ponta'), (11, 'chao')], fE=[(2, 'ponta'), (11, 'chao')])
    # novembro e dezembro: segura firme e empurra com o corpo todo
    def firme(): a.atua(6, maoD=[(5, MAOS[0])], maoE=[(5, MAOS[1])], cotD=[(1, (-1, 0)), (6, (-1, 2))], cotE=[(1, (-1, 0)), (6, (0, 1))], incl=[(6, 3)], corpo=[(5, (0, 1))], olhos=[(3, 'aberto')], boca=[(3, 'serio')], sobre=[(4, 'DE')])
    def jorro(i, n): M[i] = len(a.q) + 3; a.atua(n, incl=[(4, 4), (12, 4), (18, 5), (n - 8, 5), (n, 2)], cab=[(t, (0, t // 4 % 2)) for t in range(8, n - 7, 4)] + [(n - 5, (0, 0))], corpo=[(3, (0, 2)), (n - 5, (0, 2)), (n, (0, 0))], alt=[(3, -1), (n - 5, -1), (n, 0)], olhos=[(2, 'fecha'), (n - 6, 'meio'), (n - 5, 'aberto')], boca=[(2, 'sorriso'), (n - 4, 'leve')], cabelo=[(3, (0, 1)), (6, (0, 0))])
    firme(); a.anda((parada(10), FAIXA), vmax=2, maos=MAOS, incl=4); jorro(10, 34); a.anda((parada(11), FAIXA), vmax=2, maos=MAOS, incl=4); jorro(11, 36)
    # a última caixa sai sozinha, bem alta, e ele acompanha com a cabeça
    M['ultima'] = len(a.q) + 2; a.atua(24, incl=[(4, 1), (24, 0)], cab=[(6, (0, -1)), (13, (1, -1)), (19, (0, 1)), (24, (0, 0))], boca=[(4, 'aberta'), (20, 'sorriso')], maoD=[(8, MAOS[0]), (18, SOLTA['T'][0])], maoE=[(10, MAOS[1]), (20, SOLTA['T'][1])], cotD=[(18, (-1, 0))], cotE=[(20, (-1, 0))], sobre=[(16, '')], corpo=[(18, (0, 0)), (20, (0, 1)), (24, (0, 0))])
    a.p.update(cotD=None, cotE=None); a.vira('F'); a.p['boca'] = 'sorriso'
    # apresenta o estoque de braços abertos: recolhe, abre além do ponto e assenta
    a.atua(13, maoD=[(3, (-6, -9)), (11, (-16, -15), 'freia'), (13, (-15, -14))], maoE=[(3, (7, -9)), (10, (18, -20), 'freia'), (13, (17, -19))], mD=[(4, 'aberta')], mE=[(4, 'aberta')], olhos=[(5, 'meio'), (6, 'feliz')], incl=[(3, -1), (10, 1)], corpo=[(3, (0, 1)), (8, (0, 0))], cab=[(9, (0, -1)), (12, (0, 0))]); M['pronto'] = len(a.q)
    a.atua(100, maoE=[(20, (17, -20)), (45, (17, -19)), (70, (17, -20)), (100, (17, -19))], maoD=[(24, (-15, -15)), (49, (-15, -14)), (74, (-15, -15)), (100, (-15, -14))], alt=[(t + d, v) for t in (6, 34, 62) for d, v in ((0, 0), (4, -1), (14, -1), (18, 0))] + [(90, 0), (94, -1), (100, -1)], olhos=[(22, 'meio'), (23, 'aberto'), (52, 'meio'), (53, 'fecha'), (55, 'meio'), (56, 'aberto'), (74, 'meio'), (75, 'feliz')], cab=[(74, (0, 0)), (78, (0, -1)), (82, (0, 1)), (86, (0, 0))]); return a.firma_bracos()

def carrinho(I, x, y, dz, cheio):
    """x, y: centro. dz: tremor da caçamba. cheio: de 1 a 0."""
    I.sombra(x + 8, y - 6, 6, 12, 0); [I.caixa(x + a, y + b, 0, 4, 2, 4, '#34324a') for a, b in ((-9, -6), (5, -6), (-9, 4), (5, 4))]
    c = COR['azul']; z = 4 + dz; I.caixa(x - 10, y - 7, z, 20, 14, 2, COR['grafite']); I.caixa(x - 10, y - 7, z + 2, 20, 1, 8, c); I.caixa(x - 10, y - 7, z + 2, 1, 14, 8, c)
    n = math.ceil(cheio * 16); lug = [(a, b, h) for h in range(2) for b in range(2) for a in range(4)]
    for a, b, h in lug[:max(0, min(8, n))] + lug[8:n]: I.caixa(x - 9 + a * 4, y - 5 + b * 5, z + 2 + h * 4, 5, 5, 5, COR['papelao'], contorno=LINHA)
    I.caixa(x - 10, y + 6, z + 2, 20, 1, 8, c); I.caixa(x + 9, y - 7, z + 2, 1, 14, 8, c); I.linha_x(x - 8, x + 8, y + 7, z + 6, tom(rgb(c), 1.4))
    [I.caixa(x - 12, y + b, z + 6, 2, 2, 8, COR['metal']) for b in (-6, 4)]; I.caixa(x - 13, y - 7, z + 13, 2, 14, 2, COR['vermelho'])
LINHA = tom(rgb(COR['papelao']), -2.4)

PISO = '#e9dfcb'
def cenario():
    piso = rgb(PISO); im = Image.new('RGBA', (W, H), piso); I = Iso(im, OX, OY)
    for a in range(-300, 500, 40): I.linha_y(-300, 500, a, 0, tom(piso, -.5)); I.linha_x(-300, 500, a, 0, tom(piso, -.5))
    for b in (FAIXA - 18, FAIXA + 16): I._losango(-200, b, 0, 700, 2, rgb('#f2c14e'))
    for i, m in enumerate('JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ'.split()): I.caixa(i * PASSO, 0, 0, 16, 16, 2, COR['madeira'], contorno=tom(rgb(COR['madeira']), -1.6)); X, Y = I.p(i * PASSO + 8, 23); texto(im, X + 1, Y - 2, m, 'tinta_', meio=True)
    for i, ch in enumerate(TOTAIS[0]): titulo(im, 128 + i * 24 - (6 if i > 1 else 0), 36, ch, 4, 0, 1, ('#f7b93e', '#e08a2c', '#2b2030'))
    texto(im, 128, 44, 'CONTRIBUIÇÕES EM 2026', 'tinta_'); texto(im, 128, 59, TOTAIS[1], 'tinta_'); texto(im, 128 + larg(TOTAIS[1]) + 6, 59, 'COMMITS DESDE 2024', 'cinza_'); texto(im, 128, 71, TOTAIS[2], 'tinta_'); texto(im, 128 + larg(TOTAIS[2]) + 6, 71, 'PRS INTEGRADOS', 'cinza_')
    L = Iso(im, 14, H - 16); L.caixa(0, 0, 0, 5, 5, 5, COR['papelao'], contorno=LINHA); texto(im, 24, H - 21, f'{UNID} CONTRIBUIÇÕES', 'cinza_'); return im

class Estoque:
    def __init__(s):
        s.a = roteiro(); M = s.a.marcas; s.n = len(s.a.q); s.fundo = cenario(); s.voos = []          # (mês, lugar, quadro em que sai, duração, altura do arco)
        for i, n in enumerate(CAIXAS):
            for k in range(n):
                fim = i == 11 and k == n - 1; t = M['ultima'] if fim else M[i] + (k * 3 if n < 4 else k * 2 if n < 10 else k if n < 20 else k // 2); s.voos.append((i, k, t, 18 if fim else VOO, 46 if fim else 24))
        s.jorra = {f for i in (9, 10, 11) for f in range(M[i] - 4, max(t for m, k, t, *_r in s.voos if m == i and t < M['ultima']) + 1)}
    def quadro(s, f):
        im = s.fundo.copy(); I = Iso(im, OX, OY); q = s.a.q[f]; soltas, topo, pousou = [], [2] * 12, [0] * 12; cx = lambda g: s.a.q[max(0, min(s.n - 1, g))]['x'] + 24
        for i, k, t, dur, arco in s.voos:
            if f < t: continue
            resto = MESES[i] / UNID; h = 5 if k < CAIXAS[i] - 1 or resto >= CAIXAS[i] else max(1, round(5 * (resto - CAIXAS[i] + 1))); camada, r = divmod(k, 9); x1, y1, z1 = i * PASSO + r % 3 * 5 + 1, r // 3 * 5 + 1, 2 + camada * 5; u = (f - t) / dur
            if u >= 1: v = f - t - dur; dz, dh = (0, -1) if v < 2 and h > 2 else (1, 0) if v in (3, 4) else (0, 0); I.caixa(x1, y1, z1 + dz, 5, 5, h + dh, COR['papelao'], contorno=LINHA); topo[i] = max(topo[i], z1 + h); pousou[i] += 1
            else: soltas.append((u, lerp(cx(t) - 2, x1, u), lerp(FAIXA - 2, y1, u), lerp(8, z1, u) + 4 * arco * u * (1 - u), h))
        for i, m in enumerate(MESES):
            if pousou[i] or m == 0 and f > s.a.marcas[5] - 4: X, Y = I.p(i * PASSO + 8, 8, topo[i] + 8); v = round(m * pousou[i] / CAIXAS[i]) if m else 0; t = f'{v:,}'.replace(',', '.'); [miudo(im, X + 1 + a, Y - 5 + b, t, PISO, True) for a in (-1, 0, 1) for b in (-1, 0, 1)]; miudo(im, X + 1, Y - 5, t, 'tinta_', True)
        corpo, maos, X, Y = desenha(q); X, Y = OX + X, OY + Y; alto = max(0, -q['p']['corpo'][1]) if q['ar'] else 0
        for v in soltas: v[0] < .2 and I.caixa(*(round(c) for c in v[1:4]), 5, 5, v[4], COR['papelao'], contorno=LINHA)
        I.sombra_oval(q['x'] + 1, q['y'] - 1, 0, 10 - min(4, alto // 2), 4); im.paste(corpo, (X, Y), corpo); treme = f in s.jorra and f % 4 < 2; carrinho(I, q['x'] + 24, FAIXA, int(treme), sum(f < t for _, _, t, *_r in s.voos) / len(s.voos))
        if maos: im.paste(maos, (X, Y - int(treme)), maos)
        for v in sorted(soltas, key=lambda v: -v[0]): v[0] >= .2 and I.caixa(*(round(c) for c in v[1:4]), 5, 5, v[4], COR['papelao'], contorno=LINHA)
        return im
def quadros():
    """Abre com o estoque cheio, que é o que aparece para quem vê parado; a troca de cena volta ao começo do ano."""
    E = Estoque(); p = E.a.marcas['pronto'] + 30; m = len(MOSAICO); fim = E.quadro(E.n - 1); zero = E.quadro(0)
    troca = [trocando(fim if k < m // 2 else zero, b) for k, b in enumerate(MOSAICO)]
    return [E.quadro(f) for f in range(p, E.n)] + troca + [E.quadro(f) for f in range(p)]
def trocando(q, b): return q.resize((max(1, W // b), max(1, H // b)), 0).resize((W, H), 0)
