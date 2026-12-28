"""Motor isométrico 2:1 em pixels: caixas, paredes, placas e sombras, com uma luz só (de cima, à esquerda)."""
import colorsys, functools
from PIL import Image, ImageDraw

def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
CONTORNO = rgb('#2b2030')
@functools.lru_cache(None)
def tom(c, passo):
    """Rampa com mudança de matiz: a sombra puxa para o roxo e a luz para o amarelo."""
    h, l, s = colorsys.rgb_to_hls(*(v / 255 for v in c[:3])); alvo = .72 if passo < 0 else .13; d = (alvo - h + .5) % 1 - .5
    if s > .04: h = (h + max(-.02, min(.02, d)) * min(1.6, abs(passo))) % 1
    l = max(.05, min(.97, l + passo * (.085 if passo > 0 else .1))); s = min(1, s * (1 - .06 * abs(passo)) + (.05 if passo < 0 else 0))
    return tuple(round(v * 255) for v in colorsys.hls_to_rgb(h, l, s)) + (255,)

class Iso:
    """x desce para a direita, y desce para a esquerda, z sobe. (ox, oy) é onde fica o ponto (0, 0, 0)."""
    def __init__(s, im, ox, oy, reg=None): s.im, s.d, s.ox, s.oy, s.reg = im, ImageDraw.Draw(im), ox, oy, reg      # reg: lista onde os volumes são anotados, na ordem em que são pintados
    def p(s, x, y, z=0): return s.ox + x - y, s.oy + (x + y) / 2 - z
    def anota(s, nome, *v):
        if s.reg is not None: s.reg.append((nome, *v))
    def _col(s, X, a, b, c):
        if 0 <= X < s.im.width and b >= a: s.d.line((X, a, X, b), fill=c)
    def caixa(s, x, y, z, w, d, h, cor, contorno=True, topo=None, lados=None):
        x, y, z, w, d, h = (round(v) for v in (x, y, z, w, d, h)); c = rgb(cor) if isinstance(cor, str) else cor
        s.anota('caixa', x, y, z, w, d, h)
        t = rgb(topo) if topo else tom(c, 1); L = rgb(lados) if lados else c; e, r, luz = L, tom(L, -1.35), tom(t, 1); k = CONTORNO if contorno is True else contorno
        X0 = s.ox + x - y - d; oy = s.oy
        for i in range(w + d):
            tras = (x + y + d - i if i < d else x + i - d + y) // 2 + oy - z - h; frente = (x + i + y + d if i < w else x + w + y + d - (i - w)) // 2 + oy - z - h
            s._col(X0 + i, tras, frente, t); 
            if h: s._col(X0 + i, frente + 1, frente + h, e if i < w else r)
            if h and contorno and 0 < i < w + d - 1: s._col(X0 + i, frente, frente, luz if i < w else tom(t, .4))
            if k: s._col(X0 + i, tras, tras, k); s._col(X0 + i, frente + h, frente + h, k)
        if k:
            a = (x + y + d) // 2 + oy - z; s._col(X0, a - h, a, k); a = (x + w + y) // 2 + oy - z; s._col(X0 + w + d - 1, a - h, a, k)
        if h > 2 and contorno: a = (x + w + y + d) // 2 + oy - z; s._col(X0 + w, a - h + 1, a - 1, tom(L, .7))
    def chao(s, x, y, z, w, d, cor): s._losango(x, y, z, w, d, rgb(cor) if isinstance(cor, str) else cor)
    def _losango(s, x, y, z, w, d, c):
        x, y, z, w, d = (round(v) for v in (x, y, z, w, d))
        for i in range(w + d):
            a = (x + y + d - i if i < d else x + i - d + y) // 2 + s.oy - z; b = (x + i + y + d if i < w else x + w + y + d - (i - w)) // 2 + s.oy - z; s._col(s.ox + x - y - d + i, a, b, c)
    def parede_y(s, x, y, z, w, h, cor):
        """Retângulo num plano y constante (lado esquerdo das coisas), correndo em x."""
        c = rgb(cor) if isinstance(cor, str) else cor; x, y, z, w, h = (round(v) for v in (x, y, z, w, h))
        for i in range(w): b = (x + i + y) // 2 + s.oy - z; s._col(s.ox + x + i - y, b - h + 1, b, c)
    def parede_x(s, x, y, z, d, h, cor):
        """Retângulo num plano x constante (lado direito das coisas), correndo em y."""
        c = rgb(cor) if isinstance(cor, str) else cor; x, y, z, d, h = (round(v) for v in (x, y, z, d, h))
        for i in range(d): b = (x + y + i) // 2 + s.oy - z; s._col(s.ox + x - y - i, b - h + 1, b, c)
    def linha_x(s, x0, x1, y, z, cor):
        c = rgb(cor) if isinstance(cor, str) else cor
        for x in range(round(x0), round(x1)): s._col(s.ox + x - round(y), (x + round(y)) // 2 + s.oy - round(z), (x + round(y)) // 2 + s.oy - round(z), c)
    def linha_y(s, y0, y1, x, z, cor):
        c = rgb(cor) if isinstance(cor, str) else cor
        for y in range(round(y0), round(y1)): s._col(s.ox + round(x) - y, (round(x) + y) // 2 + s.oy - round(z), (round(x) + y) // 2 + s.oy - round(z), c)
    def escurece(s, pts, passo=-.9):
        """Sombra no chão: troca cada pixel pelo tom mais escuro da própria cor."""
        px = s.im.load(); W, H = s.im.size
        for X, Y in pts:
            if 0 <= X < W and 0 <= Y < H: px[X, Y] = tom(px[X, Y], passo)
    def sombra(s, x, y, w, d, z=0):
        x, y, w, d = (round(v) for v in (x, y, w, d)); pts = set()
        for i in range(w + d):
            a = (x + y + d - i if i < d else x + i - d + y) // 2 + s.oy - z; b = (x + i + y + d if i < w else x + w + y + d - (i - w)) // 2 + s.oy - z
            pts.update((s.ox + x - y - d + i, Y) for Y in range(a, b + 1))
        s.escurece(pts)
    def sombra_oval(s, x, y, z, rx, ry):
        X, Y = s.p(x, y, z); s.escurece({(round(X) + i, round(Y) + j) for i in range(-rx, rx + 1) for j in range(-ry, ry + 1) if (i / rx) ** 2 + (j / ry) ** 2 <= 1})
