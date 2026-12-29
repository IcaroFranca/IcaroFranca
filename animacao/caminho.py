"""O filme: o caminho de um pedido por cinco sistemas. Junta o roteiro do personagem ao mundo e desenha cada quadro."""
import math, pathlib
from PIL import Image, ImageDraw
from iso import Iso, rgb, tom, CONTORNO
from base import *
from base import G
from ator import PERNA, desenha, tela, ritmo, Rota, Ator
from roteiro import filme, capa, ALAVANCA, BOTAO, MESA, ESTEIRA, viagem
from caminhao import caminhao, PISO
from parque import mundo, SAIDA, PAV, ROTA, COR, cadeira, press

W, H = 282, 188
AQUI = pathlib.Path(__file__).resolve().parent
FUMACA = Image.open(AQUI / 'fumaca.png').convert('RGBA'); FUMACA = [FUMACA.crop((k * 112, 0, k * 112 + 112, 92)) for k in range(16)]
CAMERA = [(16, 58), (174, 137), (80, 231), (226, 304), (136, 394)]      # centro da tela em cada parada; de uma para a outra a câmera anda em passos inteiros
FRASE = ['SGC', 'PORTAL DE CHAMADOS', 'FOCCOAPI', 'SGQ', 'FINANCEIRO']
CAPA, MOSAICO = 92, (4, 4, 10, 10, 18, 18, 6, 6)

def fumaca(im, X, Y, f):
    """f: quadros desde o estouro."""
    k = f // 2
    if 0 <= k < 16: g = FUMACA[k]; im.paste(g, (round(X - g.width / 2), round(Y - g.height * .66)), g)
def clarao(im, X, Y, f):
    """O clarão do impacto cresce e encolhe na frente do objeto, que reaparece de fora para dentro."""
    if f < 4: return fumaca(im, X, Y, f)
    X, Y, d, b = round(X), round(Y), ImageDraw.Draw(im), rgb('#ffffff')
    if f < 7: r = (17, 13, 7)[f - 4]; d.ellipse((X - r, Y - r, X + r, Y + r), fill=b)
    elif f < 9: r = (8, 4)[f - 7]; d.line((X - r, Y, X + r, Y), fill=b); d.line((X, Y - r, X, Y + r), fill=b); d.rectangle((X - 1, Y - 1, X + 1, Y + 1), fill=b)      # termina num brilho em cruz
def na_rota(d, pts=ROTA):
    for (a, b), (c, e) in zip(pts, pts[1:]):
        n = abs(c - a) + abs(e - b)
        if d <= n: return a + (c > a) * d, b + (e > b) * d, 'x' if c != a else 'y'
        d -= n
    return *pts[-1], 'y'
def desliza(ini, fim, vmax):
    """Posições inteiras de ini a fim, acelerando e freando 1 por quadro."""
    o, d, s = [], 0, 1 if fim > ini else -1
    for v in ritmo(Rota([(0, 0), (abs(fim - ini), 0)]), vmax): d += v; o.append(ini + s * d)
    return o

# ================================================== coisas que se mexem
def item(I, tipo, x, y, z, k=1., risco=0., azul=1.):
    """k: 1 = normal, menor = amassado, maior = esticado (o volume não muda)."""
    g = 1 / math.sqrt(max(.2, k)); w = lambda v: max(2, round(v * g)); h = lambda v: max(1, round(v * k))
    if tipo == 'planilha':
        A, D = w(15), w(11); X, Y = x - A // 2, y - D // 2; T = z + h(2); I.caixa(X, Y, z, A, D, h(2), '#fff4dc'); I._losango(X + 1, Y + 1, T, A - 2, 3, rgb('#3aa66b')); [I.linha_x(X + 1, X + A - 1, Y + b, T, '#c9c2b4') for b in range(6, D - 1, 2)]; [I.linha_y(Y + 4, Y + D - 1, X + a, T, '#c9c2b4') for a in (A // 3, 2 * A // 3)]
    elif tipo in ('pedido', 'projeto'):
        A, D = w(18), w(14); X, Y = x - A // 2, y - D // 2; T = z + h(4); I.caixa(X, Y, z, A, D, h(4), COR['vermelho'] if tipo == 'pedido' else COR['azul'])
        if tipo == 'pedido': I._losango(X + 4, Y + 3, T, A - 8, D - 6, rgb(COR['creme'])); I.linha_x(X + 6, X + A - 6, Y + D // 2, T, COR['tinta'])
        else:
            if azul < 1: n = round((A - 2) * azul); I._losango(X + 1 + n, Y + 1, T, A - 2 - n, D - 2, tom(rgb(COR['vermelho']), 1)); n < A - 9 and I._losango(max(X + 4, X + 1 + n), Y + 3, T, X + A - 4 - max(X + 4, X + 1 + n), D - 6, rgb(COR['creme']))
            c = '#d9ecff'; n = round((A - 4) * clamp(risco * 2)); I.linha_x(X + 2, X + 2 + n, Y + 3, T, c); I.linha_x(X + 2, X + 2 + n, Y + D - 4, T, c); risco > .5 and I.linha_y(Y + 3, Y + 3 + round((D - 6) * clamp(risco * 4 - 2)), X + 6, T, c); risco > .75 and I.linha_y(Y + 3, Y + 3 + round((D - 6) * clamp(risco * 4 - 3)), X + A - 6, T, c)
    elif tipo == 'caixa':
        A, D, B = w(15), w(15), h(12); X, Y = x - A // 2, y - D // 2
        I.caixa(X, Y, z, A, D, B, COR['papelao']); f = x - 1
        I._losango(f, Y, z + B, 3, D, rgb('#f3dfb4')); I.parede_y(f, Y + D, z + B - 5, 3, 5, '#f3dfb4')
    else: cadeira(I, x, y, z, k)
def folha_no_ar(I, a, b, u, alto):
    """A planilha gira no ar: os quatro cantos vão do retângulo de frente (na mão) para o losango deitado (na esteira)."""
    (ax, ay), (bx, by, bz) = a, b; p = [I.p(bx + dx, by + dy, bz) for dx, dy in ((-7, -5), (8, -5), (8, 6), (-7, 6))]; q = [(ax, ay), (ax + 15, ay), (ax + 15, ay + 9), (ax, ay + 9)]
    e = suave(u); z = 4 * alto * u * (1 - u); P = [(lerp(m[0], n[0], u), lerp(m[1], n[1], u) - z) for m, n in zip(q, p)]; cx, cy = sum(v[0] for v in P) / 4, sum(v[1] for v in P) / 4; c = [(cx + lerp(m[0] - ax - 7.5, n[0] - sum(v[0] for v in p) / 4, e), cy + lerp(m[1] - ay - 4.5, n[1] - sum(v[1] for v in p) / 4, e)) for m, n in zip(q, p)]
    pt = lambda s, t: (round(lerp(lerp(c[0][0], c[1][0], s), lerp(c[3][0], c[2][0], s), t)), round(lerp(lerp(c[0][1], c[1][1], s), lerp(c[3][1], c[2][1], s), t))); d = I.d
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): d.polygon([(X + dx, Y + dy) for X, Y in (pt(0, 0), pt(1, 0), pt(1, 1), pt(0, 1))], fill=CONTORNO)
    d.polygon([pt(0, 0), pt(1, 0), pt(1, 1), pt(0, 1)], fill=rgb('#fff4dc')); d.polygon([pt(0, 0), pt(1, 0), pt(1, .25), pt(0, .25)], fill=rgb('#3aa66b')); [d.line([pt(.04, t), pt(.96, t)], fill=rgb('#c9c2b4')) for t in (.5, .75)]; [d.line([pt(s, .32), pt(s, .96)], fill=rgb('#c9c2b4')) for s in (.33, .66)]
def baforada(I, x, y, f):
    X, Y = I.p(x, y, 5 + f * .8); X, Y = round(X), round(Y); r = (2, 3, 4, 5, 5, 4, 3, 2, 1)[f // 2]
    for dx, dy, q, c in ((0, 0, r, '#8a83b0'), (-1, -1, r - 1, '#a9a6cf'), (-1 - r // 3, -1 - r // 3, r // 2, '#e6e6f7')): q >= 0 and I.d.ellipse((X + dx - q, Y + dy - q, X + dx + q, Y + dy + q), fill=rgb(c))
def balao(im, X, Y, f, tipo, dura):
    """Balão que salta e, no fim, encolhe. f: quadros desde que nasceu; dura: quadros até começar a sair."""
    if f < 0 or f >= dura + 5: return
    q = elastico((f + 1) / 13) if f < dura else (1.12, .8, .45, .2, .05)[f - dura]
    if q <= .12: return
    d = ImageDraw.Draw(im); c, b = {'texto': ('#ffffff', '#8d8898'), 'resposta': ('#cfe4ff', '#3f7fd0'), 'certo': ('#3aa66b', '#23734c')}[tipo]; w, h = (9, 9) if tipo == 'certo' else (15, 8); w, h = round(w * q), round(h * q); X, Y = round(X), round(Y)
    d.polygon([(X - 3, Y - 2), (X + 4, Y - 2), (X, Y + 4)], fill=CONTORNO); d.rounded_rectangle((X - w - 1, Y - 2 * h - 1, X + w + 1, Y + 1), 3, fill=CONTORNO); d.rounded_rectangle((X - w, Y - 2 * h, X + w, Y), 2, fill=rgb(c)); d.polygon([(X - 2, Y - 1), (X + 3, Y - 1), (X, Y + 2)], fill=rgb(c))
    if q > .7 and f <= dura:
        if tipo == 'certo': d.line([(X - 5, Y - 9), (X - 2, Y - 6), (X + 5, Y - 13)], fill=rgb('#ffffff'), width=2)
        else: [d.line((X - 11, Y - 12 + k * 4, X - 11 + round((20, 15, 18)[k] * clamp((f - 5 - k * 5) / 6)), Y - 12 + k * 4), fill=rgb(b)) for k in range(3) if f >= 5 + k * 5]
def alavanca(I, f, M):
    """O cabo gira em volta da base, acompanhando a mão; depois volta sozinho e balança."""
    x, y, w, d, h = ALAVANCA; X, Y = I.p(x + w / 2, y + d / 2, 2 + h); X, Y = math.floor(X), math.floor(Y); u = f - M['larga']
    if f < M['pega']: t = (6, -7)
    elif u < 0: t = f                                                    # presa na mão: quem desenha é a posição da mão
    else: a = math.radians(lerp(-130, -49, 1 - math.exp(-u / 5) * math.cos(u / 4.2))); t = (round(9 * math.cos(a)), round(9.4 * math.sin(a)))
    return (X, Y), t
def desenha_alavanca(I, base, t):
    (X, Y), (a, b) = base, t; d = I.d; I.caixa(ALAVANCA[0] + 2, ALAVANCA[1] + 2, 2 + ALAVANCA[4], 5, 3, 1, COR['tinta'], contorno=False)
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)): d.line([(X + dx, Y + dy), (X + a + dx, Y + b + dy)], fill=CONTORNO)
    d.line([(X, Y), (X + a, Y + b)], fill=rgb(COR['metal'])); d.ellipse((X + a - 3, Y + b - 3, X + a + 3, Y + b + 3), fill=CONTORNO); d.ellipse((X + a - 2, Y + b - 2, X + a + 2, Y + b + 2), fill=rgb(COR['vermelho'])); d.point((X + a - 1, Y + b - 1), fill=rgb('#ffb3a6'))
def estacao(I, f, M, teclas):
    """Mesa com teclado e monitor na FoccoAPI. O código aparece conforme ele digita."""
    x, y, w, d, h = MESA; I.sombra(x + w, y + 1, 4, d - 1, 2); I.caixa(x, y, 2, w, d, h, '#6f6ab8', topo='#efeaf8'); T = 2 + h
    I.caixa(x + 7, y + 1, T, 3, 2, 3, COR['grafite']); I.caixa(x + 2, y, T + 3, 12, 3, 12, '#3c3a4c'); I.parede_y(x + 3, y + 3, T + 4, 10, 10, '#20304f'); n = sum(f >= t for t, _ in teclas); envia = f - M['enter']
    if envia < 14: q = min(n, 13); [I.parede_y(x + 4, y + 3, T + 11 - k * 2, min(8, max(0, q * 2 - k * 8)), 1, ('#8fe0a6', '#9fd0ff', '#f7b93e', '#8fe0a6')[k]) for k in range(4) if q * 2 > k * 8]
    if 0 <= envia < 14: I.parede_y(x + 3, y + 3, T + 4, 10, 10, '#2f7d5a'); I.parede_y(x + 5, y + 3, T + 8, 6, 2, '#ffffff')
    elif envia >= 14: v = clamp((f - M['enter'] - 14) / (M['pronto'] - M['enter'] - 14)); I.parede_y(x + 4, y + 3, T + 7, 8, 3, '#3d5480'); v > 0 and I.parede_y(x + 4, y + 3, T + 7, max(1, round(8 * v)), 3, '#8fe0a6')
    I.caixa(x + 1, y + 4, T, 7, 8, 1, '#4a4760', contorno=False); toca = {x0 for t, x0 in teclas if t <= f <= t + 1}; [I.parede_y(x + 2 + a * 2, y + 5 + b * 2, T + 1, 1, 1, '#d8d4ea') for a in range(3) for b in range(4)]
def vao(I, fora=0):
    """Máscara do que se vê pela saída do gabinete, mais o pedaço da caixa que já passou dela."""
    m = Image.new('L', I.im.size); V = Iso(m, I.ox, I.oy); V.parede_x(334, 196, 10, 20, 17, (255,))
    if fora > 0: c = Image.new('RGBA', I.im.size); Iso(c, I.ox, I.oy).caixa(334, 199, 11, fora, 15, 12, COR['tinta']); m.paste(255, (0, 0), c)
    return m
def saindo(I, x, y, z):
    """A caixa atravessa a saída inteira, sem emenda: a parede do gabinete só esconde o que ainda está atrás dela."""
    if x + 8 <= 334: return
    cheia = I.im.copy(); item(Iso(cheia, I.ox, I.oy), 'caixa', x, y, z); I.anota('caixa', 334, 199, 11, x + 8 - 334, 15, 12); I.im.paste(cheia, (0, 0), vao(I, x + 8 - 334))
def boca(I, chega=None):
    """A saída do gabinete: pelo vão se vê a esteira vindo de dentro, cada vez mais escura, e a caixa em cima dela."""
    dentro = I.im.copy(); J = Iso(dentro, I.ox, I.oy); J.parede_x(334, 194, 8, 24, 24, '#2b2648'); borda, tapete = tom(rgb(COR['esteira']), 1), rgb('#454357')
    for k, passo in enumerate((-2.4, -1.6, -.8)): x = 316 + k * 6; J._losango(x, 197, 10, 6, 18, tom(borda, passo)); J._losango(x, 199, 10, 6, 14, tom(tapete, passo))
    if chega: c = tom(rgb(COR['papelao']), min(0, (chega - 334) * .22)); J.caixa(chega - 15, 199, 11, 15, 15, 12, c)
    I.im.paste(dentro, (0, 0), vao(I))
    I.parede_x(334, 195, 27, 22, 2, '#7b7ad6'); I.parede_x(334, 195, 10, 1, 17, '#7b7ad6'); I.parede_x(334, 216, 10, 1, 17, '#7b7ad6')      # moldura
def tunel(I, f, M, chegando=None):
    """O ERP: um gabinete sobre a esteira, com a torre de luzes em cima. Trabalha entre o ENTER e o 'pronto'."""
    e = f - M['enter'] - 6; liga = e >= 0 and f < M['pronto']; pisca = lambda n: (e // 3 + n) % 5 < 3
    for k in (1, 2):
        for q in range(5): on = e > 6 + k * 5; I.parede_y(280 + k * 21, 162, 6 + q * 6, 2, 2, '#8fe0a6' if on and pisca(k * 2 + q * 3) else '#5d5a7c'); on and I.parede_y(284 + k * 21, 162, 6 + q * 6, 2 + (e // 4 + k * 3 + q * 2) % 7, 2, '#9fd0ff')
    antes, m = I.im.copy(), Image.new('RGBA', I.im.size); Iso(m, I.ox, I.oy).caixa(334, 197, 0, 28, 18, 10, COR['tinta'])
    r = (0, 0, 1, 1)[e % 4] if liga and f < M['pronto'] - 3 else 0; I.caixa(292, 190, 2, 42, 32, 30 + r, COR['roxo']); boca(I, chegando)
    I.im.paste(antes, (0, 0), m); I.anota('peça', *SAIDA)      # o trecho que já saiu fica na frente da parede do gabinete
    I.caixa(298, 194, 32 + r, 30, 22, 22, '#7b7ad6'); [I.parede_y(301 + a * 6, 216, 36 + r + b * 5, 4, 3, ('#8fe0a6' if (a * 5 + b * 3 + e // 3) % 7 < 4 else '#f7b93e') if liga else '#8fe0a6' if e >= 0 else '#4b4a94') for a in range(4) for b in range(3)]
    for k, ch in enumerate('API'):
        g = G(ch).load(); [I.parede_y(296 + k * 12 + a * 2, 222, 9 + r + (9 - b) * 2, 2, 2, COR['creme']) for a in range(5) for b in range(12) if g[a, b]]
    if liga:
        for k in range(4):   # dados saltam da torre para os racks
            u = (e - 3 - k * 6) / 12
            if 0 < u < 1: I.caixa(round(lerp(312, 290 + k * 14, u)), round(lerp(200, 152, u)), round(lerp(54, 40, u) + 26 * math.sin(math.pi * u)), 5, 5, 5, (COR['ouro'], COR['verde'], COR['vermelho'], COR['azul'])[k])
def tracador(I, f, M):
    """A cabeça do traçador vai e volta riscando o projeto, e volta ao centro."""
    s = f - M['toque2'] - 4; risca = 0 <= s < 28; a = 7 * math.sin(s / 28 * math.pi * 4) if risca else 0; I.caixa(214, 62 + round(a), 34, 8, 8, 7, COR['azul'])
    if risca: I.d.line([I.p(218, 66 + a, 33), I.p(218 + 6 * math.cos(s * .7), 66 + a, 15)], fill=rgb('#9fe4ff'))
    I.caixa(215, 77, 2, 6, 5, 44, COR['metal']); I.caixa(214, 50, 41, 8, 33, 6, COR['azul'])
BARRAS = (9, 14, 11, 19, 26)
def dre(I, f, M):
    """As moedas saem do caminhão e cada uma empurra uma barra da DRE."""
    for k, h in enumerate(BARRAS):
        n = f - M['embarca'] - 3 - k * 5; q = elastico((n - 12) / 18); I.caixa(493 + k * 11, 291, 6, 9, 9, max(1, round(3 + h * q)), COR['ouro'] if k == 4 else COR['verde']); u = n / 12
        if 0 < u < 1: X, Y = I.p(lerp(474, 497 + k * 11, u), lerp(366, 295, u), lerp(12, 11, u) + 17 * math.sin(math.pi * u)); X, Y = round(X), round(Y); r = (4, 3, 1, 3)[(n // 2 + k) % 4]; I.d.ellipse((X - r - 1, Y - 5, X + r + 1, Y + 5), fill=CONTORNO); I.d.ellipse((X - r, Y - 4, X + r, Y + 4), fill=rgb(COR['ouro'])); I.d.line((X - r + 1, Y - 2, X - r + 1, Y + 1), fill=rgb('#ffe9a3'))

# ================================================== legenda e capa
def etiqueta(im, a, b, c, e):
    d = ImageDraw.Draw(im); d.rounded_rectangle((a + 1, b + 2, c + 1, e + 2), 3, fill=rgb(COR['tinta'])); d.rounded_rectangle((a, b, c, e), 3, fill=rgb('#fffaf0'), outline=CONTORNO)
def legenda(im, i, f, sai=None):
    """Ficha com o número da parada, o sistema e o que acontece ali. f: quadros desde que entrou; sai: quadros desde que começou a sair."""
    y = 159 + (round(30 * (1 - elastico((f + 1) / 14))) if sai is None else (0, -1, 2, 9, 19, 30)[min(5, sai)])
    if y >= 188: return
    n = max(0, f - 4) * 2; etiqueta(im, 7, y, 274, y + 25); d = ImageDraw.Draw(im); cor = rgb(COR[PAV[i][5]]); d.rounded_rectangle((11, y + 4, 27, y + 21), 2, fill=tom(cor, -.6), outline=CONTORNO); texto(im, 17, y + 9, str(i + 1), '#ffffff')
    texto(im, 33, y + 4, FRASE[i][:n], 'tinta_'); texto(im, 33, y + 15, PAV[i][8][:max(0, n - 6)], 'cinza_'); a = f'{PAV[i][6]} COMMITS'; texto(im, 269 - larg(a), y + 4, a[:n], 'azul_')
def ator_da_capa(): a = Ator(0, 0, 'F'); capa(a, CAPA + 4); return a.firma_bracos()
def abertura():
    """O parque inteiro em miniatura, com o nome, as cinco paradas numeradas e o personagem apresentando."""
    base, OX, OY, _ = mundo(letreiros=False); E = 3; x0, y0 = OX - 104 - 119 * E, OY - 42 - 2 * E; mini = Image.new('RGBA', (W, H)); fonte, px = base.crop((x0, y0, x0 + W * E, y0 + H * E)).load(), mini.load()
    for y in range(H):   # cada pixel da miniatura é a cor que mais aparece no bloco de 3 x 3: reduz sem borrar
        for x in range(W): b = [fonte[x * E + a, y * E + c] for a in range(E) for c in range(E)]; px[x, y] = max(set(b), key=lambda c: (b.count(c), -sum(c[:3])))
    ImageDraw.Draw(mini).rectangle((0, 0, 112, 112), fill=rgb(COR['grama']))      # sem plantas atrás do nome
    pin = [((OX + X + 66 - Y - 60 - x0) / E, (OY + (X + 66 + Y + 60) / 2 - 20 - y0) / E) for _, X, Y, *_r in PAV]; a = ator_da_capa()
    def quadro(f):
        im = mini.copy(); d = ImageDraw.Draw(im); t = f / FPS
        for i, ch in enumerate('ÍCARO'): h1, s1 = pulo_letra(t, .3 + i * .07, 5) if f > 0 else (0, 1); titulo(im, 12 + i * 18, 37, ch, 3, h1, s1, ('#fffaf0', '#ffe9a3', '#2b2030'))
        for l, nome in enumerate(('FERREIRA', 'FRANÇA')): [titulo(im, 12 + i * 12, 58 + l * 19, ch, 2, *(pulo_letra(t, .5 + l * .2 + i * .05, 3) if f > 0 else (0, 1)), ('#fffaf0', '#fffaf0', '#2b2030')) for i, ch in enumerate(nome)]
        texto(im, 12, 91, 'DESENVOLVEDOR', 'tinta_'); texto(im, 12, 102, 'FULL STACK JÚNIOR', 'tinta_')
        s = (f - 40) / 46; u = suave(clamp(s)); X, Y, _ = na_rota(724 * u); X, Y = round((OX + X - Y - x0) / E), round((OY + (X + Y) / 2 - 12 - y0) / E)   # o pedido percorre o mapa
        if 0 < s < 1: d.rectangle((X - 3, Y - 3, X + 3, Y + 3), fill=CONTORNO); d.rectangle((X - 2, Y - 2, X + 2, Y + 2), fill=rgb(COR['ouro']))
        for i, (X, Y) in enumerate(pin):
            p = next(k for k in range(200) if 724 * suave(clamp((k - 40) / 46)) >= ESTEIRA[i] - 6); X, Y = round(X), round(Y - 6 * math.sin(math.pi * clamp((f - p) / 9))); c = rgb(COR[PAV[i][5]]); d.polygon([(X - 3, Y + 4), (X + 4, Y + 4), (X, Y + 10)], fill=CONTORNO); d.ellipse((X - 8, Y - 8, X + 8, Y + 8), fill=CONTORNO); d.ellipse((X - 7, Y - 7, X + 7, Y + 7), fill=tom(c, -.5)); texto(im, X - 2, Y - 3, str(i + 1), '#ffffff')
        etiqueta(im, 7, 159, 274, 184); texto(im, 15, 163, 'O CAMINHO DE UM PEDIDO', 'tinta_'); texto(im, 15, 174, 'PASSA POR CINCO SISTEMAS QUE DESENVOLVO', 'cinza_')
        q = a.q[min(f, len(a.q) - 1)]; ele, _, dx, dy = desenha(q); im.alpha_composite(ele, (68 + dx, 158 + dy)); return im
    return quadro

# ================================================== o filme
class Filme:
    def __init__(s, reg=None):
        s.a = filme(); M = s.M = s.a.marcas; s.n = len(s.a.q); s.base, s.OX, s.OY, s.pecas = mundo(reg); M['cai'] = M['solta'] + 11
        s.d = [ESTEIRA[0]] * s.n; s.cam = [CAMERA[0]] * s.n; s.troca = []
        for i in range(4):
            p = M.get(f'anda{i + 1}', M[f'vai{i + 1}']); c0 = M[f'vai{i + 1}'] - (4 if i == 3 else -4); ds = [ESTEIRA[i] + v for v in viagem(i)]
            for k in range(p + 2, s.n): s.d[k] = ds[min(k - p - 2, len(ds) - 1)]
            (x0, y0), (x1, y1) = CAMERA[i], CAMERA[i + 1]; passo = (2 if x1 > x0 else -1); N = abs(y1 - y0); cs = desliza(0, N, 2 if i == 3 else 1)
            for k in range(c0, s.n): c = cs[min(k - c0, len(cs) - 1)]; s.cam[k] = (x0 + passo * c, y0 + c)
            s.troca.append(c0 + len(cs) // 2 - 6)
        M['parte'] = M['sinal'] + 12
    def quadro(s, f, reg=None):
        M, q_ = s.M, s.a.q[f]; cx, cy = s.cam[f]; tremor = {0: (0, 2), 1: (0, -1), 2: (0, 1)}.get(f - M['bate'], (0, 0)) if f < M['vai1'] else {0: (0, 1), 1: (0, -1)}.get(f - M['monta'], (0, 0)); ax, ay = s.OX + cx - W // 2 + tremor[0], s.OY + cy - H // 2 + tremor[1]
        im = s.base.crop((ax, ay, ax + W, ay + H)); I = Iso(im, s.OX - ax, s.OY - ay, reg); s.cena(im, I, f, q_)
        i = sum(f >= t + 6 for t in s.troca); t = s.troca[i] if i < 4 else 10 ** 6; legenda(im, i, f - (s.troca[i - 1] + 6) if i else f + 30, f - t if f >= t else None); return im
    def cena(s, im, I, f, q):
        """Tudo o que se mexe, do mais longe para o mais perto."""
        M, d = s.M, s.d[f]; F = []; fila = lambda c, fn: F.append((c, len(F), fn))
        for k in range(-1, 82):   # as travessas do tapete andam junto com o item
            a = k * 9 + d % 9
            if not 0 <= a <= 724: continue
            x, y, dr = na_rota(a); X, Y = I.p(x, y, 10); quina = min(abs(x - 256), abs(x - 468)) < 8 if dr == 'x' else min(abs(y - 66), abs(y - 206)) < 8
            if -20 < X < W + 20 and -20 < Y < H + 20 and not quina: (I.linha_y(y - 6, y + 7, x, 10, '#5f5d74') if dr == 'x' else I.linha_x(x - 6, x + 7, y, 10, '#5f5d74'))
        for ordem, r, X, Y, v in s.pecas: fila(ordem, lambda r=r, X=X, Y=Y, v=v: (im.paste(r, (X - s.OX + I.ox, Y - s.OY + I.oy), r), [I.anota('peça', *b[1:]) for b in v]))      # paredes que a esteira contorna por trás
        # o que está na esteira
        x, y, _ = na_rota(d); z, k, tipo, risco, azul, corte = 11, 1., 'planilha', 1., 1., False; e = f - M['bate']
        if f < M['cai']: tipo = None
        elif e < 0: k = 1 + .3 * math.exp(-(f - M['cai']) / 4) * math.cos((f - M['cai']) / 2)
        elif f < M['toque2'] + 4: tipo = 'pedido'; k = .5 if e < 4 else 1 + 1.1 * math.exp(-(e - 4) / 25 * 4.2) * math.sin((e - 4) / 25 * 15 + .25)
        elif d < 432 or f < M['vai3']: tipo = 'projeto'; u = f - M['toque2'] - 4; azul = clamp(u / 9); risco = clamp((u - 6) / 22)
        elif f < M['monta'] + 3: tipo = 'caixa'; corte = y == 206 and x < 342; u = f - M['monta']; k = {0: .75, 1: .5, 2: .42}.get(u, 1 - .12 * suave(clamp((u + 6) / 6)) if u > -6 else 1.)
        else: tipo = 'cadeira'; u = f - M['monta'] - 3; k = .45 if u < 1 else 1 + .85 * math.exp(-(u - 1) / 25 * 4.2) * math.sin((u - 1) / 25 * 15 + .25)
        if tipo == 'projeto' and x >= 300 and y > 200: tipo = None              # já está dentro do gabinete da FoccoAPI
        if f >= M['chega5']:                                                     # a cadeira salta para dentro do caminhão
            j = f - M['salta']; k = poses([(-6, 1), (-1, .62), (2, 1.4), (9, 1), (14, 1.12)], j); u = clamp(j / 14); y = lerp(340, 389, u); z = 11 + 52 * 4 * u * (1 - u) + (PISO - 11) * u; k = k if j < 14 else 1 - .42 * math.exp(-(j - 14) / 5) * math.cos((j - 14) * .75)
        if M['solta'] <= f < M['cai']: h = s.a.q[M['solta'] - 1]; X, Y = tela(h['x'], h['y']); mx, my = h['p']['maoD']; fila(1000, lambda X=X, Y=Y, mx=mx, my=my: folha_no_ar(I, (I.ox + X + mx, I.oy + Y - 2 + my - 5 - PERNA), (70, 66, 13), (f - M['solta'] + 1) / 11, 30))
        fundo = min(x + y, 499) if y > 200 and x < 300 else x + y                # antes de entrar na FoccoAPI, fica atrás dela
        dentro = f >= M['chega5'] and y > 361                                    # já passou por cima da grade: quem desenha é o caminhão
        if tipo and not dentro: fila(fundo, lambda: saindo(I, round(x), round(y), round(z)) if corte else item(I, tipo, round(x), round(y), round(z), k, risco, azul))
        # clarão na frente, fumaça atrás
        for m, (a, b, c), atr in (('bate', (70, 66, 16), 0), ('monta', (430, 206, 18), 2)):
            u = f - M[m] - atr
            if 0 <= u < 32: X, Y = I.p(a, b, c); fila(1999, lambda X=X, Y=Y, u=u: clarao(im, X, Y, u)); u > 3 and fila(a + b - 1, lambda X=X, Y=Y, u=u: fumaca(im, X, Y, u))
        # máquinas
        p = f - M['aperta']; zp = round(poses([(2, 26), (7, 35), (8, 35), (11, 13)], p) if p < 15 else poses([(15, 13), (24, 34), (32, 26)], p)); fila(152, lambda: press(I, 70, 66, zp, True))
        ap = 0 <= p < 11; fila(141, lambda: I.caixa(BOTAO[0] + 2, BOTAO[1] + 1, 12, 5, 5, 1 if ap else 3, COR['vermelho']))
        fila(298, lambda: tracador(I, f, M)); fila(500, lambda: tunel(I, f, M, round(x) + 8 if corte and round(x) + 8 <= 334 else None)); fila(494.5, lambda: estacao(I, f, M, s.a.teclas)); fila(650, lambda: (I.caixa(427, 217, 2, 6, 5, 44, COR['metal']), I.caixa(426, 190, 46, 8, 33, 6, COR['verde'])))
        def lev():
            b, t = alavanca(I, f, M)
            if isinstance(t, int): X, Y = I.p(q['x'], q['y'], 2); mx, my = q['p']['maoE']; t = (round(X) + mx - b[0], round(Y) + my - 1 - PERNA - b[1])
            desenha_alavanca(I, b, t)
        fila(634, lev); fila(790, lambda: dre(I, f, M)); u = f - M['parte']; r = poses([(0, 0), (9, -8)], u) if u < 9 else -8 + (u - 9) ** 2 * .21; b = f - M['embarca']; dz = round(-4 * math.exp(-b / 5) * math.cos(b * .68)) if b >= 0 else 0
        if u > 0 and u % 6 < 3 and u < 9: dz += 1
        if r < 300: fila(900, lambda: caminhao(I, round(368 + r), dz, (lambda: item(I, tipo, round(x), round(y) + (round(368 + r) - 368 if b >= 0 else 0), round(z) + (dz if b >= 0 else 0), k)) if dentro else None, r / 6, f >= M['parte'] - 8))
        for g in range(9):   # baforadas do escapamento: cada uma fica onde nasceu, cresce, sobe e some
            c = u - 4 - g * 3; n = 4 + g * 3
            if 0 <= c < 18: yy = 366 + (poses([(0, 0), (9, -8)], n) if n < 9 else -8 + (n - 9) ** 2 * .21); fila(899, lambda c=c, yy=yy, g=g: baforada(I, 478 + g % 3 * 3, yy, c))
        # anel de varredura: a metade de trás passa por trás da cadeira, a da frente pela frente
        u = (f - M['olha'] - 5) / 22
        if 0 < u < 1:
            za = round(38 * (.5 + .5 * math.cos(u * 2 * math.pi))) + 11
            def anel(frente): r, c = [(rgb('#e2574c'), 0), (rgb('#ffb3a6'), -1)], 11; [((I.linha_x(430 - c, 430 + c, 206 + c, za + dz, k), I.linha_y(206 - c, 206 + c, 430 + c, za + dz, k)) if frente else (I.linha_x(430 - c, 430 + c, 206 - c, za + dz, k), I.linha_y(206 - c, 206 + c, 430 - c, za + dz, k))) for k, dz in r]
            fila(635.5, lambda: anel(False)); fila(636.5, lambda: anel(True))
        # o personagem: corpo na profundidade dele, mãos por cima da mesa
        corpo, maos, X, Y = desenha(q); X0, Y0 = I.ox + X, I.oy + Y - 2; alto = max(0, -q['p']['corpo'][1]) if q['ar'] else 0; rx = 10 - min(4, alto // 2)
        fila(q['x'] + q['y'], lambda: (I.anota('personagem', q['x'] - 4, q['y'] - 4, 2 + alto, 8, 8, 32), I.sombra_oval(q['x'] + 1, q['y'] - 1, 2, rx, 4 - (alto > 4)), im.paste(corpo, (X0, Y0), corpo))); maos and fila(498, lambda: im.paste(maos, (X0, Y0), maos))
        for _, _, fn in sorted(F): fn()
        # balões e varredura
        B = lambda x, y, z, m, tipo, dura, dx=0: balao(im, I.p(x, y, z)[0] + dx, I.p(x, y, z)[1], f - m, tipo, dura)
        B(70, 66, 62, M['bate'] + 18, 'certo', 22); B(188, 92, 48, M['toque1'] + 3, 'texto', 30, 6); B(218, 66, 54, M['toque2'] + 12, 'resposta', M['toque3'] - M['toque2'] - 12, 14); B(218, 66, 54, M['toque3'] + 6, 'certo', 22, 8); B(313, 205, 62, M['pronto'] + 1, 'certo', 22); B(430, 206, 58, M['olha'] + 29, 'certo', 24)
def obstaculos():
    """Móveis em que ninguém pode pisar: x, y, largura, fundo, nome."""
    return [(*BOTAO[:4], 'comando do SGC'), (*ALAVANCA[:4], 'comando do SGQ'), (*MESA[:4], 'mesa'), (292, 190, 42, 32, 'gabinete'), (67, 77, 6, 5, 'prensa'), (215, 77, 6, 5, 'traçador'), (427, 217, 6, 5, 'arco')] + [(18, 57, 247, 18, 'esteira'), (247, 75, 18, 140, 'esteira'), (265, 197, 212, 18, 'esteira'), (459, 215, 18, 134, 'esteira')]
def mosaico(q, b): return q.resize((max(1, W // b), max(1, H // b)), 0).resize((W, H), 0)
def quadros():
    F = Filme(); ab = abertura(); out = [ab(f) for f in range(CAPA)]; m = len(MOSAICO)
    out += [mosaico(ab(CAPA + k) if k < m // 2 else F.quadro(0), b) for k, b in enumerate(MOSAICO)]; out += [F.quadro(f) for f in range(F.n)]
    out += [mosaico(F.quadro(F.n - 1) if k < m // 2 else ab(0), b) for k, b in enumerate(MOSAICO)]; return out
