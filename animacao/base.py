"""Letras em pixels, curvas de movimento e gravação das animações."""
import math, pathlib
from PIL import Image, ImageChops
from iso import rgb

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FPS, ZOOM = 25, 3          # 282 x 3 = 846 px, a largura exata do README no GitHub
TINTAS = dict(tinta_='#2b2030', cinza_='#6b6478', azul_='#284f8e')
cor_de = lambda c: rgb(TINTAS.get(c, c)) if isinstance(c, str) else c

# ---------- fonte de 5x7 desenhada à mão ----------
_g = '''A 01110 10001 10001 11111 10001 10001 10001|B 11110 10001 10001 11110 10001 10001 11110|C 01111 10000 10000 10000 10000 10000 01111|D 11110 10001 10001 10001 10001 10001 11110|E 11111 10000 10000 11110 10000 10000 11111|F 11111 10000 10000 11110 10000 10000 10000|G 01111 10000 10000 10011 10001 10001 01111|H 10001 10001 10001 11111 10001 10001 10001|I 11111 00100 00100 00100 00100 00100 11111|J 00111 00010 00010 00010 00010 10010 01100|K 10001 10010 10100 11000 10100 10010 10001|L 10000 10000 10000 10000 10000 10000 11111|M 10001 11011 10101 10101 10001 10001 10001|N 10001 11001 10101 10101 10011 10001 10001|O 01110 10001 10001 10001 10001 10001 01110|P 11110 10001 10001 11110 10000 10000 10000|Q 01110 10001 10001 10001 10101 10010 01101|R 11110 10001 10001 11110 10100 10010 10001|S 01111 10000 10000 01110 00001 00001 11110|T 11111 00100 00100 00100 00100 00100 00100|U 10001 10001 10001 10001 10001 10001 01110|V 10001 10001 10001 10001 01010 01010 00100|W 10001 10001 10001 10101 10101 11011 10001|X 10001 01010 00100 00100 00100 01010 10001|Y 10001 10001 01010 00100 00100 00100 00100|Z 11111 00001 00010 00100 01000 10000 11111|0 01110 10001 10011 10101 11001 10001 01110|1 00100 01100 00100 00100 00100 00100 01110|2 01110 10001 00001 00110 01000 10000 11111|3 11110 00001 00001 01110 00001 00001 11110|4 00010 00110 01010 10010 11111 00010 00010|5 11111 10000 11110 00001 00001 10001 01110|6 01110 10000 10000 11110 10001 10001 01110|7 11111 00001 00010 00100 01000 01000 01000|8 01110 10001 10001 01110 10001 10001 01110|9 01110 10001 10001 01111 00001 00001 01110|. 00000 00000 00000 00000 00000 01100 01100|, 00000 00000 00000 00000 01100 00100 01000|! 00100 00100 00100 00100 00100 00000 00100|? 01110 10001 00001 00110 00100 00000 00100|- 00000 00000 00000 11111 00000 00000 00000|+ 00000 00100 00100 11111 00100 00100 00000|/ 00001 00001 00010 00100 01000 10000 10000|: 00000 01100 01100 00000 01100 01100 00000|> 01000 00100 00010 00001 00010 00100 01000'''
FONTE = {l[0]: l[2:].split() for l in _g.split('|')}
ACENTO = {'Á': 'A/', 'É': 'E/', 'Í': 'I/', 'Ó': 'O/', 'Ú': 'U/', 'Â': 'A^', 'Ê': 'E^', 'Ô': 'O^', 'Ã': 'A~', 'Õ': 'O~', 'À': 'A`', 'Ç': 'C,'}
def glifo(ch):
    """Imagem 5x12: 3 linhas para acento, 7 de letra e 2 de cedilha."""
    m = Image.new('L', (5, 12)); base, ac = ACENTO.get(ch, ch + ' ')
    for y, l in enumerate(FONTE.get(base, ['00000'] * 7)):
        for x, b in enumerate(l):
            if b == '1': m.putpixel((x, y + 3), 255)
    for x, y in {'/': [(3, 0), (2, 1)], '`': [(1, 0), (2, 1)], '^': [(2, 0), (1, 1), (3, 1)], '~': [(1, 0), (3, 0), (0, 1), (2, 1), (4, 1)][0:2] + [(0, 1), (2, 1)], ',': [(2, 10), (1, 11)]}.get(ac, []): m.putpixel((x, y), 255)
    return m
MIUDA = {l[0]: l[2:] for l in """A 010101111101101|B 110101110101110|C 011100100100011|D 110101101101110|E 111100110100111|F 111100110100100|G 011100101101011|H 101101111101101|I 111010010010111|J 001001001101010|K 101101110101101|L 100100100100111|M 1000111011101011000110001|N 10011101101110011001|O 010101101101010|P 110101110100100|Q 010101101111011|R 110101110101101|S 011100010001110|T 111010010010010|U 101101101101111|V 101101101010010|W 1000110001101011101110001|X 101101010101101|Y 101101010010010|Z 111001010100111|0 010101101101010|1 010110010010111|2 110001010100111|3 110001010001110|4 101101111001001|5 111100110001110|6 011100111101111|7 111001010010010|8 111101111101111|9 111101111001110|. 000000000000010|/ 001001010100100""".split('|')}
passo_miudo = lambda c: 3 if c == '.' else len(MIUDA.get(c, '0' * 15)) // 5 + 1
def larg_miuda(t): return sum(map(passo_miudo, t)) - 1
def miudo(im, x, y, t, cor, meio=False):
    x = round(x - larg_miuda(t) / 2) if meio else round(x); y = round(y)
    for ch in t:
        g = MIUDA.get(ch, '0' * 15); w = len(g) // 5
        for k, b in enumerate(g):
            if b == '1':
                X, Y = x + k % w - (ch == '.'), y + k // w
                if 0 <= X < im.width and 0 <= Y < im.height: im.putpixel((X, Y), cor_de(cor))
        x += passo_miudo(ch)
_cache = {}
def G(ch): return _cache.setdefault(ch, glifo(ch))
passo = lambda ch: 4 if ch == '.' else 6
def larg(t, e=1): return sum(map(passo, t)) * e - e
def texto(im, x, y, t, cor, e=1, sombra=None, meio=False):
    if meio: x -= larg(t, e) // 2
    for ch in t:
        if ch != ' ':
            g = G(ch) if e == 1 else G(ch).resize((5 * e, 12 * e), 0)
            if sombra: im.paste(cor_de(sombra), (round(x + e), round(y - 3 * e + e)), g)
            im.paste(cor_de(cor), (round(x), round(y - 3 * e)), g)
        x += passo(ch) * e
def titulo(im, x, base, ch, e, dy, sy, cores):
    """Letra grande com volume, que amassa e estica pela base."""
    g = G(ch); w, h = round(5 * e / sy), round(12 * e * sy); g = g.resize((w, h), 0); X, Y = round(x + (5 * e - w) / 2), round(base + dy - 10 * e * sy)
    for k in range(max(1, e // 2 + 1), 0, -1): im.paste(cor_de(cores[2]), (X + k, Y + k), g)
    im.paste(cor_de(cores[1]), (X, Y), g); im.paste(cor_de(cores[0]), (X, Y), Image.composite(g, Image.new('L', g.size), Image.linear_gradient('L').resize(g.size, 0).point(lambda v: 255 if v < 150 else 0)))

# ---------- movimento ----------
lerp = lambda a, b, u: a + (b - a) * u
clamp = lambda v, a=0., b=1.: max(a, min(b, v))
suave = lambda u: (lambda u: u * u * (3 - 2 * u))(clamp(u))
def poses(ch, t):
    """Pose a pose, com aceleração e desaceleração entre as chaves."""
    if t <= ch[0][0]: return ch[0][1]
    for (a, x), (b, y) in zip(ch, ch[1:]):
        if t <= b: return lerp(x, y, suave((t - a) / (b - a)))
    return ch[-1][1]
def pulo_letra(t, t0, alt):
    u = (t - t0) / .48
    if -.35 < u <= 0: return 0, 1 - .22 * math.sin((u + .35) / .35 * math.pi)
    if 0 < u < 1: return -alt * 4 * u * (1 - u), 1 + .22 * abs(1 - 2 * u)
    if 1 <= u < 2: return 0, 1 - .3 * math.exp(-(u - 1) * 4) * math.cos((u - 1) * 11)
    return 0, 1

def elastico(u):
    """Vai além do alvo e volta: exagero e acomodação."""
    return 0 if u <= 0 else 1 if u >= 1 else 1 - math.exp(-6 * u) * math.cos(u * 9) * (1 - u)

# ---------- gravação ----------
class Ampliado:
    """Quadro pequeno que só cresce na hora de gravar: em tamanho cheio, o filme ocuparia mais de 1 GB de memória."""
    mode, has_transparency_data, n_frames = 'pequeno', False, 1
    def __init__(s, im): s.im = im
    def seek(s, _): pass
    def convert(s, modo): return s.im.convert(modo).resize((s.im.width * ZOOM, s.im.height * ZOOM), 0)
def salva(nome, quadros, parado=0, reserva=()):
    """Grava três arquivos: WebP a 25 quadros por segundo, GIF a 12,5 (para navegador antigo) e PNG parado (para quem desativa animações).
    O GIF só aceita 255 cores: as de 'reserva' entram sempre, e o resto da paleta fica com as mais usadas."""
    pasta = RAIZ / 'assets'; pasta.mkdir(exist_ok=True); quadros = [q.convert('RGB') for q in quadros]; peq = [Ampliado(q) for q in quadros]
    arq = pasta / f'{nome}.webp'; peq[0].convert('RGB').save(arq, save_all=True, append_images=peq[1:], duration=1000 // FPS, loop=0, lossless=True, quality=70, method=4, kmin=0, kmax=0); print(arq.name, len(quadros), 'quadros', arq.stat().st_size // 1024, 'KB')
    peq[parado].convert('RGB').quantize(255, dither=0).save(pasta / f'{nome}.png', optimize=True); quadros = quadros[::2]; cores = {}
    for q in quadros:
        for n, c in q.getcolors(70000): cores[c] = cores.get(c, 0) + n
    pal = [c for c, _ in sorted(cores.items(), key=lambda i: (i[0] not in reserva, -i[1]))][:255]; P = Image.new('P', (1, 1)); P.putpalette(sum(pal, ()) + (0, 0, 0) * (256 - len(pal))); ind = [q.quantize(palette=P, dither=0) for q in quadros]; out = []
    for i, q in enumerate(ind):   # o que não mudou vira transparente: o arquivo fica bem menor
        if i: igual = ImageChops.difference(Image.frombytes('L', q.size, q.tobytes()), Image.frombytes('L', q.size, ind[i - 1].tobytes())).point(lambda v: 255 if v == 0 else 0); q = q.copy(); q.paste(255, (0, 0), igual)
        out.append(q.resize((q.width * ZOOM, q.height * ZOOM), 0))
    arq = pasta / f'{nome}.gif'; out[0].save(arq, save_all=True, append_images=out[1:], duration=2000 // FPS, loop=0, optimize=False, disposal=1, transparency=255); print(arq.name, len(out), 'quadros', len(cores), 'cores', arq.stat().st_size // 1024, 'KB')
