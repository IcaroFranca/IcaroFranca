"""O parque: cinco pavilhões ligados por uma esteira. Aqui só o que fica parado."""
import math, random
from PIL import Image, ImageChops, ImageDraw
from iso import Iso, rgb, tom, CONTORNO
from base import G, texto, miudo, larg
from roteiro import BOTAO, ALAVANCA

COR = dict(sgc='#f2a48b', portal='#9cc4f0', focco='#a3a8ea', sgq='#f5d47c', fin='#9ad6a6', grama='#93cc7a', pedra='#e2d6bf', esteira='#5b5a70', faixa='#f7b93e', madeira='#b9784f', metal='#c3c6d2', grafite='#5b5a70', creme='#fff6e0', tinta='#2b2030', azul='#3f7fd0', verde='#3aa66b', vermelho='#e2574c', ouro='#f7b93e', papelao='#d9a066', roxo='#5c5bb0')
# nome, x, y, largura, fundo, cor, commits, PRs, frase
PAV = [('SGC', 0, 0, 132, 104, 'sgc', 993, 141, 'A PROPOSTA VIRA PEDIDO'), ('PORTAL', 172, 0, 132, 104, 'portal', 426, 297, 'O ITEM ESPECIAL VIRA UM CHAMADO'), ('FOCCOAPI', 212, 140, 132, 104, 'focco', 31, 53, 'OS SISTEMAS CONSULTAM O ERP'),
       ('SGQ', 384, 140, 132, 104, 'sgq', 95, 49, 'A QUALIDADE FICA REGISTRADA'), ('FINANCEIRO', 424, 280, 132, 84, 'fin', 195, 5, 'A VENDA CHEGA À DRE')]
ROTA = [(18, 66), (256, 66), (256, 206), (468, 206), (468, 340)]      # a esteira
PAREDE = 42
SAIDA = (334, 197, 0, 143, 18, 10)      # o trecho da esteira que sai do gabinete da FoccoAPI

def letras_y(I, x, y, z, t, cor, e=2):
    """Texto pintado na parede do fundo, à direita (corre em x)."""
    if not isinstance(cor, tuple): letras_y(I, x + 1, y, z - 1, t, rgb('#6b4a5e'), e); cor = rgb(cor)
    for ch in t:
        g = G(ch).load()
        for i in range(5):
            for j in range(12):
                if g[i, j]: I.parede_y(x + i * e, y, z + (9 - j) * e, e, e, cor)
        x += 6 * e
def letras_x(I, x, y, z, t, cor, e=2):
    """Texto na parede do fundo, à esquerda: lê-se do y maior para o menor."""
    if not isinstance(cor, tuple): letras_x(I, x, y - 1, z - 1, t, rgb('#4a3a5e'), e); cor = rgb(cor)
    for ch in t:
        g = G(ch).load()
        for i in range(5):
            for j in range(12):
                if g[i, j]: I.parede_x(x, y - (i + 1) * e, z + (9 - j) * e, e, e, cor)
        y -= 6 * e
def bola(d, X, Y, r, cor):
    """Volume redondo: a mesma forma empilhada, cada vez mais clara e deslocada para a luz."""
    c = rgb(cor); d.ellipse((X - r - 1, Y - r - 1, X + r + 1, Y + r + 1), fill=CONTORNO); d.ellipse((X - r, Y - r, X + r, Y + r), fill=tom(c, -1.2)); d.ellipse((X - r, Y - r, X + r - 2, Y + r - 3), fill=c); q = r * .62; d.ellipse((X - r * .72, Y - r * .8, X - r * .72 + q * 1.5, Y - r * .8 + q * 1.3), fill=tom(c, 1))
def arvore(I, x, y, e=1., cor='#5fae5e'):
    I.anota('árvore', x - 6, y - 6, 0, 12, 12, round(26 * e)); I.sombra_oval(x + 5, y - 3, 0, round(11 * e), round(5 * e)); I.caixa(x - 2, y - 2, 0, 4, 4, round(9 * e), COR['madeira']); X, Y = I.p(x, y, 0)
    for dx, dy, r in ((-6, -15, 7), (6, -15, 7), (0, -22, 9)): X0, Y0 = X + dx * e, Y + dy * e; q = r * e; I.d.ellipse((X0 - q - 1, Y0 - q - 1, X0 + q + 1, Y0 + q + 1), fill=CONTORNO)
    c = rgb(cor)
    for dx, dy, r in ((-6, -15, 7), (6, -15, 7), (0, -22, 9)): X0, Y0, q = X + dx * e, Y + dy * e, r * e; I.d.ellipse((X0 - q, Y0 - q, X0 + q, Y0 + q), fill=tom(c, -1.2))
    for dx, dy, r in ((-7, -17, 6), (4, -17, 5), (-1, -24, 8)): X0, Y0, q = X + dx * e, Y + dy * e, r * e; I.d.ellipse((X0 - q, Y0 - q, X0 + q, Y0 + q), fill=c)
    for dx, dy, r in ((-9, -19, 3), (-3, -27, 4)): X0, Y0, q = X + dx * e, Y + dy * e, r * e; I.d.ellipse((X0 - q, Y0 - q, X0 + q, Y0 + q), fill=tom(c, 1))
def moita(I, x, y, flor=None):
    I.anota('moita', x - 5, y - 5, 0, 10, 10, 5); I.sombra_oval(x + 3, y - 2, 0, 9, 4); X, Y = I.p(x, y); bola(I.d, X + 4, Y - 4, 5, '#5fae5e'); bola(I.d, X - 4, Y - 4, 5, '#5fae5e')
    if flor: [I.d.rectangle((X + a, Y + b, X + a + 1, Y + b + 1), fill=rgb(flor)) for a, b in ((-6, -6), (-2, -3), (3, -7), (6, -3))]
def vaso(I, x, y, z=2):
    I.sombra(x + 5, y - 5, 6, 10, z); I.caixa(x - 4, y - 4, z, 8, 8, 7, '#d9634f'); X, Y = I.p(x, y, z + 7); [bola(I.d, X + a, Y + b, r, '#5fae5e') for a, b, r in ((-3, -5, 4), (4, -6, 4), (0, -11, 5))]
def tela(I, x, y, z, w, h, cor='#284f8e'):
    """Monitor virado para a frente-esquerda, com base."""
    I.caixa(x + w // 2 - 2, y - 2, z, 5, 4, 3, COR['grafite']); I.caixa(x, y - 2, z + 3, w, 4, h, '#3c3a4c'); I.parede_y(x + 2, y + 2, z + 5, w - 4, h - 4, cor)
def quadro(I, x, z, w, h, moldura=COR['madeira'], fundo=COR['creme']): I.parede_y(x - 1, I.py, z - 1, w + 2, h + 2, tom(rgb(moldura), -1)); I.parede_y(x, I.py, z, w, h, fundo)

def cadeira(I, x, y, z, k=1., cor=COR['azul']):
    """Cadeira de escritório; k estica ou amassa mantendo o volume."""
    h = lambda v: max(1, round(v * k)); g = 1 / math.sqrt(k); w = round(13 * g); X, Y = I.p(x, y, z)
    I.d.line((X - 7, Y - 1, X + 7, Y - 1), fill=CONTORNO); I.d.line((X - 4, Y + 2, X + 4, Y - 4), fill=CONTORNO); I.d.line((X - 4, Y - 4, X + 4, Y + 2), fill=CONTORNO); [I.d.rectangle((X + a, Y + b, X + a + 1, Y + b + 1), fill=CONTORNO) for a, b in ((-8, -1), (7, -1), (-5, 3), (4, 3))]
    I.caixa(x - 1, y - 1, z + 1, 3, 3, h(6), COR['metal']); s = z + 1 + h(6); I.caixa(x - w // 2, y - w // 2, s, w, w, h(4), cor); I.caixa(x - w // 2 - 1, y - w // 2, s + h(4), 4, w, h(14), cor); I.parede_x(x - w // 2 + 3, y - w // 2 + 2, s + h(4) + 2, w - 4, h(9), tom(rgb(cor), .7))

def pavilhao(I, i, abertura):
    """Piso, faixas, duas paredes do fundo e o vão por onde a esteira entra."""
    _, X, Y, W, D, cor, *_r = PAV[i]; c = rgb(COR[cor]); esc = tom(c, -.8)
    I.sombra(X + W, Y + 8, 7, D, 0); I.caixa(X, Y, 0, W, D, 2, tom(c, .55), contorno=CONTORNO)
    for a in range(22, W, 22): I.linha_y(Y + 1, Y + D, X + a, 2, tom(c, .1))
    for b in range(22, D, 22): I.linha_x(X + 1, X + W, Y + b, 2, tom(c, .1))
    ey0 = 48 if abertura == 'esq' else D
    I.caixa(X - 4, Y - 4, 0, 4, ey0 + 4, PAREDE, tom(c, .2)); I.parede_x(X, Y, 2, ey0, 4, esc); I.sombra(X, Y, 5, ey0, 2)
    if abertura != 'dir': parede_direita(I, i, 0)
    return X, Y, c
def parede_direita(I, i, x0=64):
    """A outra parede do fundo. Com x0 > 0 sobra um vão: a esteira passa por trás dela, então ela é pintada depois."""
    _, X, Y, W, D, cor, *_r = PAV[i]; c = rgb(COR[cor]); I.caixa(X + x0, Y - 4, 0, W - x0, 4, PAREDE, tom(c, .2)); I.parede_y(X + x0, Y, 2, W - x0, 4, tom(c, -.4)); I.sombra(X + max(5, x0), Y, W - max(5, x0), 4, 2)
def janela_x(I, x, y, z, d, h): I.parede_x(x, y - 1, z - 1, d + 2, h + 2, COR['creme']); I.parede_x(x, y, z, d, h, '#8fd0ee'); I.parede_x(x, y + d // 2, z, 1, h, COR['creme']); [I.parede_x(x, y + a, z + h - 4 - a // 2, 2, 3, '#d8f3fb') for a in (2, 4)]

def esteira(I, *quais):
    """Trechos da esteira, sem emenda nas curvas: cada um cobre a curva inteira e o tapete segue por cima."""
    s = [(18, 57, 247, 18), (247, 57, 18, 158), (247, 197, 230, 18), (459, 197, 18, 152)]; borda, tapete, faixa = tom(rgb(COR['esteira']), 1), rgb('#454357'), rgb(COR['faixa'])
    for n in quais:
        x, y, w, d = s[n]; I.sombra(x + w, y, 5, d, 0) if d > w else I.sombra(x + 2, y - 4, w, 4, 0)
        I.caixa(x, y, 0, w, d, 10, COR['esteira'], contorno=CONTORNO); I.parede_y(x + 1, y + d, 5, w - 1, 2, faixa); I.parede_x(x + w, y + 2, 5, d - 2, 2, tom(faixa, -1)); I._losango(x + 2, y + 2, 10, w - 4, d - 4, tapete)
        if n == 2 and I.reg is not None: I.reg.pop(); I.anota('caixa', x, y, 0, 45, d, 10); I.anota('caixa', 292, y, 0, 42, d, 10); I.anota('caixa', *SAIDA)      # antes, dentro e depois do gabinete
        if n in (1, 3): I._losango(x - 2, y + 1, 10, 4, 16, borda); I._losango(x - 3, y + 2, 10, 6, 14, tapete)      # abre a curva para o trecho de antes
        if n == 2: I._losango(x + 1, y - 2, 10, 16, 4, borda); I._losango(x + 2, y - 3, 10, 14, 6, tapete)
def press(I, x, y, z, frente):
    """Pórtico sobre a esteira. frente=False desenha a perna de trás; True, a da frente, a viga e o cabeçote na altura z."""
    if not frente: I.caixa(x - 3, y - 15, 2, 6, 5, 44, COR['metal'])
    else: I.caixa(x - 7, y - 7, z, 14, 14, 7, COR['vermelho']); I.caixa(x - 2, y - 2, z + 7, 4, 4, max(1, 46 - z - 7), COR['metal']); I.caixa(x - 3, y + 11, 2, 6, 5, 44, COR['metal']); I.caixa(x - 4, y - 16, 46, 8, 33, 6, COR['ouro'])

def mundo(reg=None, letreiros=True):
    """Desenha o parque inteiro numa tela grande. Devolve a imagem, onde fica o ponto (0, 0) e as peças que cobrem o que passa atrás delas."""
    escreve_y, escreve_x = (letras_y, letras_x) if letreiros else (lambda *a: None,) * 2; reg = [] if reg is None else reg; pecas = []; W, H, ox, oy = 1140, 800, 640, 170; im = Image.new('RGBA', (W, H), rgb(COR['grama'])); I = Iso(im, ox, oy, reg); r = random.Random(7); claro, escuro = tom(rgb(COR['grama']), .7), tom(rgb(COR['grama']), -.7)
    for _ in range(530):   # tufos de capim, três folhas cada
        X, Y = r.randrange(W), r.randrange(H); c = claro if r.random() < .5 else escuro; [im.putpixel((min(W - 1, X + a), min(H - 1, Y + b)), c) for a, b in ((0, 1), (0, 0), (2, 1), (2, 0), (1, 2), (1, 1))]
    pedra = rgb(COR['pedra'])
    for x, y, w, d in ((132, 48, 40, 56), (214, 104, 58, 36), (344, 188, 40, 56), (426, 244, 58, 36)):
        I.caixa(x, y, 0, w, d, 2, pedra, contorno=tom(pedra, -1.4)); [I.linha_y(y + 1, y + d, x + a, 2, tom(pedra, -.6)) for a in range(14, w, 14)]; [I.linha_x(x + 1, x + w, y + b, 2, tom(pedra, -.6)) for b in range(14, d, 14)]
    asf = rgb('#8b8798'); I.caixa(436, 364, 0, 64, 760, 1, asf, contorno=tom(asf, -1.2)); [I.chao(466, y, 1, 3, 12, COR['creme']) for y in range(372, 1110, 26)]
    fora = sorted([(-30, 40), (-24, 84), (60, -26), (150, -24), (106, 150), (40, 147), (150, 150), (348, 26), (336, 84), (350, -20), (190, 200), (180, 160), (196, 262), (372, 110), (440, 104), (558, 166), (546, 230), (238, 296), (320, 286), (384, 290), (392, 350), (400, 420), (582, 298), (606, 350), (546, 404), (530, 460), (-10, 150), (300, -40), (150, 250), (330, 350), (520, 110), (600, 250)], key=sum); feitas = set()
    def plante(i):
        """Planta o que fica atrás do pavilhão i (ou, com None, tudo o que sobrou)."""
        for k, (x, y) in enumerate(fora):
            if i is not None: _, X, Y, W, D, *_r = PAV[i]
            if k in feitas or (i is not None and not ((x < X and Y - 40 < y < Y + D + 24) or (y < Y and X - 40 < x < X + W + 24))): continue
            feitas.add(k); moita(I, x, y, ('#ffffff', '#f58fa8', None)[k % 3]) if k % 3 == 1 else arvore(I, x, y, 1.15 if k % 2 else .95, '#5fae5e' if k % 4 else '#7cbf5a')
    # 1. SGC
    plante(0); X, Y, c = pavilhao(I, 0, 'nada'); I.py = Y; t = COR['tinta']; escreve_y(I, X + 8, Y, 22, 'SGC', COR['creme']); quadro(I, X + 54, 10, 70, 26)
    for k, cc in enumerate(('azul', 'ouro', 'verde')): I.parede_y(X + 57 + k * 22, Y, 31, 19, 3, COR[cc]); [I.parede_y(X + 58 + k * 22, Y, 25 - q * 6, 17, 4, '#d5d2dc') for q in range((3, 2, 1)[k])]
    I.parede_x(X, Y + 18, 9, 52, 26, COR['madeira']); I.parede_x(X, Y + 20, 11, 48, 22, '#cdeef2'); [I.parede_x(X, Y + a, b, w, h, '#8cc98c') for a, b, w, h in ((24, 14, 14, 12), (34, 20, 18, 10), (50, 13, 12, 9))]; [I.parede_x(X, Y + a, b, 2, 3, COR['vermelho']) for a, b in ((28, 21), (42, 25), (56, 17))]; janela_x(I, X, Y + 80, 14, 16, 16)
    I.sombra(X + 46, Y + 14, 5, 16, 2); I.caixa(X + 12, Y + 12, 2, 34, 16, 13, COR['madeira']); I.caixa(X + 10, Y + 10, 15, 38, 20, 2, '#d99a6c'); tela(I, X + 18, Y + 18, 17, 20, 13); [I.parede_y(X + 21, Y + 20, 23 + a * 3, w, 2, '#9fd0ff') for a, w in enumerate((8, 12, 6))]; vaso(I, X + 122, Y + 12)
    # 2. Portal
    plante(1); X, Y, c = pavilhao(I, 1, 'esq'); I.py = Y; escreve_y(I, X + 8, Y, 22, 'PORTAL', COR['creme']); quadro(I, X + 88, 10, 34, 26, COR['metal'], '#e9f1fb')
    for a in range(3):
        for b in range(3): I.parede_y(X + 90 + a * 11, Y, 12 + b * 8, 9, 6, COR[('ouro', 'vermelho', 'azul', 'verde')[(a * 2 + b) % 4]])
    janela_x(I, X, Y + 14, 14, 24, 18); I.sombra(X + 80, Y + 12, 5, 18, 2); I.caixa(X + 14, Y + 12, 2, 66, 16, 13, '#6fa0dc'); I.caixa(X + 12, Y + 10, 15, 70, 20, 2, COR['creme'])
    for a in (18, 50): tela(I, X + a, Y + 18, 17, 20, 13, '#284f8e'); I.parede_y(X + a + 3, Y + 20, 24, 10, 5, '#ffffff'); I.parede_y(X + a + 5, Y + 20, 22, 2, 2, '#ffffff')
    vaso(I, X + 122, Y + 12)
    press(I, 70, 66, 26, False); press(I, 218, 66, 26, False); esteira(I, 0)      # as pernas de trás saem de trás da esteira
    # 3. FoccoAPI
    plante(2); X, Y, c = pavilhao(I, 2, 'dir'); I.py = Y; escreve_x(I, X, Y + 98, 20, 'FOCCOAPI', COR['creme']); pecas.append(peca(I, 335, [v for v in reg if v[1:4] == (X - 4, Y - 4, 0)])); esteira(I, 1); n0 = len(reg); parede_direita(I, 2)
    for k in range(3):
        a = X + 66 + k * 21; I.sombra(a + 17, Y + 6, 4, 16, 2); I.caixa(a, Y + 6, 2, 17, 16, 36, COR['grafite']); [I.parede_y(a + 2, Y + 22, 5 + q * 6, 13, 4, '#34324a') for q in range(5)]
    pecas.append(peca(I, 470, reg[n0:]))
    # 4. SGQ
    plante(3); X, Y, c = pavilhao(I, 3, 'esq'); I.py = Y; escreve_y(I, X + 8, Y, 22, 'SGQ', COR['creme'], 2); janela_x(I, X, Y + 14, 14, 24, 18); quadro(I, X + 54, 9, 26, 28, COR['madeira']); [I.parede_y(X + 57, Y, 29 - q * 6, 4, 4, COR['verde']) or I.parede_y(X + 64, Y, 30 - q * 6, 13, 2, '#8d8898') for q in range(4)]
    quadro(I, X + 92, 14, 28, 20, COR['ouro']); I.parede_y(X + 96, Y, 27, 20, 2, '#8d8898'); I.parede_y(X + 96, Y, 23, 14, 2, '#8d8898'); I.parede_y(X + 109, Y, 16, 7, 6, COR['vermelho'])
    I.sombra(X + 96, Y + 12, 5, 22, 2); I.caixa(X + 14, Y + 12, 2, 82, 22, 6, COR['madeira']); [cadeira(I, X + 28 + k * 27, Y + 24, 8, 1, COR[q]) for k, q in enumerate(('vermelho', 'verde', 'roxo'))]; vaso(I, X + 118, Y + 14); I.caixa(427, 191, 2, 6, 5, 44, COR['metal']); esteira(I, 2)
    # 5. Financeiro
    plante(4); X, Y, c = pavilhao(I, 4, 'dir'); I.py = Y; escreve_x(I, X, Y + 80, 20, 'DRE', COR['creme']); janela_x(I, X, Y + 10, 14, 24, 18); pecas.append(peca(I, 700, [v for v in reg if v[1:4] == (X - 4, Y - 4, 0)])); esteira(I, 3); n0 = len(reg); parede_direita(I, 4); I.sombra(X + 126, Y + 8, 4, 18, 2); I.caixa(X + 66, Y + 8, 2, 60, 18, 4, COR['creme']); quadro(I, X + 72, 20, 48, 16); [I.parede_y(X + 75, Y, 23 + q * 5, 42, 1, '#d5d2dc') for q in range(3)]
    I.sombra(X + 124, Y + 48, 5, 18, 2); I.caixa(X + 104, Y + 48, 2, 20, 18, 20, COR['metal']); I.parede_y(X + 107, Y + 66, 5, 14, 14, '#9a9dad'); I.parede_y(X + 112, Y + 66, 9, 5, 5, COR['tinta'])
    pecas.append(peca(I, 745, reg[n0:]))
    for x, y, w, d, h in (BOTAO, ALAVANCA): I.sombra(x + w, y, 4, d, 2); I.caixa(x, y, 2, w, d, h, COR['metal'])
    plante(None)
    for p in pecas:      # o que foi coberto depois por outra coisa sai da peça
        px, fim = p[1].load(), im.load(); [px.__setitem__((a, b), (0, 0, 0, 0)) for a in range(p[1].width) for b in range(p[1].height) if px[a, b][3] and px[a, b] != fim[a + p[2], b + p[3]]]
    return im, ox, oy, pecas
def peca(I, ordem, vol):
    """Recorta da imagem o que esses volumes ocupam: (profundidade, imagem, x, y, volumes)."""
    m = Image.new('RGBA', I.im.size); J = Iso(m, I.ox, I.oy); [J.caixa(*v[1:], COR['tinta']) for v in vol]; a, b, c, d = m.getbbox()
    r = Image.new('RGBA', (c - a, d - b)); r.paste(I.im.crop((a, b, c, d)), (0, 0), m.crop((a, b, c, d))); return ordem, r, a, b, vol
if __name__ == '__main__':
    im, ox, oy, _ = mundo(); im.convert('RGB').save('../parque.png'); print(im.size, len(im.getcolors(10**6)), 'cores')
    ims = []
    for n, X, Y, W, D, *_r in PAV: a, b = ox + (X + 66) - (Y + 52), oy + (X + 66 + Y + 52) // 2; ims.append(im.crop((a - 141, b - 102, a + 141, b + 86)))
    o = Image.new('RGB', (282 * 2 * 2 + 6, 3 * 382)); [o.paste(q.convert('RGB').resize((564, 376), 0), (k % 2 * 570, k // 2 * 382)) for k, q in enumerate(ims)]; o.save('../pav.png')
