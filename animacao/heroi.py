"""O personagem: um esqueleto com mãos e pés em pontos exatos e peças em pixels fixos.

Nada é redimensionado nem girado: cada peça é um desenho fechado, colocado em posição inteira.
Vistas: 'T' três quartos para a direita, 'F' de frente e 'E' três quartos para a esquerda (espelho de 'T').
As posições são em pixels da tela, a partir do ponto do chão entre os pés (x para a direita, y para baixo).
"""
import functools
from PIL import Image, ImageChops
from iso import rgb
from rosto import TONS, cabeca

COR = {**TONS, **{k: rgb(v) for k, v in {
    'C': '#4d5a78', 'L': '#7584a6', 'S': '#39445c',                    # casaco: base, luz e sombra
    'J': '#6a94bd', 'V': '#8fb5d8', 'D': '#4a7199',                    # jeans
    'N': '#34557b', 'M': '#34557b',                                  # dobras da calça e sombra do casaco sobre ela
    'W': '#f3f1e9', 'w': '#b9cdd2', 's': '#7c8a99',                    # tênis
    't': '#2bd4d4', 'T': '#1a9aa6', 'P': '#fff4dc', 'B': '#3f7fd0',    # cordão e crachá
    'q': '#3c3a4c', 'Q': '#5b5a70', 'v': '#3aa66b', 'y': '#c9c2b4',    # objetos
    'x': '#9fd8ee', 'X': '#d8f3fb', 'o': '#8d5b3c', 'O': '#c08a55'}.items()}}
CONTORNO = TONS['#']
ALCANCE_BRACO, ALCANCE_PERNA = 11.8, 12                                # até onde um membro estica, em pixels

def desenho(txt): return [l for l in txt.strip('\n').split('\n')]
TRONCO = desenho("""
....CCCCCC....
..LLCCCCCCCS..
.LLCCCCCCCCCS.
.LCCCCCCCCCSS.
.LCCCCCCCCCSS.
.LCCCCCCCCCSS.
.CCCCCCCCCCSS.
.CCCCCCCCCCSS.
..CCCCCCCCCSS.
..CCCCCCCCSSS.
..SSSSSSSSSSS.""")
CRACHA = desenho("""
.TT.
PPPP
PBBP
PPPP""")
# tênis: desenho, planta do pé (o ponto que fica preso no chão) e tornozelo
PES = {
 'chao': (desenho("""
.WW...
WWWWW.
wWWWWW
ssWWWW
..ssss"""), (4, 4), (1, 0)),
 'ponta': (desenho("""
.WW...
WWWW..
sWWWW.
.sWWWW
..sWWW
...sss"""), (4, 5), (1, 0)),
 'calcanhar': (desenho("""
.WW.WW
WWWWWW
WWWWW.
ssWW..
.ss..."""), (5, 5), (1, 0)),
 'tras': (desenho("""
..WWW
sWWWW
sWWWW
sWWWW
.sWW."""), (2, 4), (3, 0)),
 'ar': (desenho("""
.WWW.
WWWWW
sWWWW
.sWWw
..sss"""), (3, 4), (1, 0)),
 'frente': (desenho("""
.WWW.
WWWWW
WWWWW
wWWWw
sssss"""), (2, 4), (2, 0)),
 'frente_ponta': (desenho("""
.WWW.
WWWWW
sWWWs
.sss."""), (2, 3), (2, 0))}
DE_FRENTE = {'chao': 'frente', 'calcanhar': 'frente', 'ponta': 'frente_ponta', 'ar': 'frente_ponta', 'tras': 'frente_ponta'}
MAOS = {   # desenho e centro
 'punho': (desenho("""
.ee.
eeee
eeed
.dd."""), (1, 1)),
 'aperta': (desenho("""
.eee.
eeeee
.dddd"""), (2, 1)),
 'aberta': (desenho("""
..eee
e.ded
eeeee
.eeee
..ed."""), (2, 2)),
 'aberta_fora': (desenho("""
..ee.
e.eee
eeeee
.eeee
.ed.."""), (2, 2))}
OBJETOS = {
 'planilha': desenho("""
vvvvvvvvvvvvvvv
vvvvvvvvvvvvvvv
PPPPyPPPPyPPPPP
yyyyyyyyyyyyyyy
PPPPyPPPPyPPPPP
yyyyyyyyyyyyyyy
PPPPyPPPPyPPPPP
yyyyyyyyyyyyyyy
PPPPyPPPPyPPPPP"""),
 'tablet': desenho("""
......qq......
....qqxxqq....
..qqxxXXxxqq..
qqxxXXxxxxxxqq
qqqxxxxXXxxqqq
..qqqxxxxqqq..
....qqqqqq....
......qq......"""),
 'tablet_lado': desenho("""
.qq
qqx
qqx
qqx
qqx
qqx
qqx
qqx
qq."""),
 'tablet_vira': desenho("""
......qq.
...qqqxxq
qqqxxXxxq
qxxxXXxxq
.qxxXxxxq
.qxxxxxqq
..qxxqqq.
..qqqq..."""),
 'lente': desenho("""
...ooooo...
..oxxxxxo..
.oxXXxxxxo.
oxXXxxxxxxo
oxXxxxxxxxo
oxxxxxxxxxo
oxxxxxxxxxo
oxxxxxxxXxo
.oxxxxxXxo.
..oxxxxxo..
...ooooo...
.....oo....
.....OO....
.....OO...."""),
 'lupa': desenho("""
...ooooo...
..oiiiiio..
.oihhhhiio.
oihhhhhhiio
oihhiihhiio
oihhiihhiio
oihhhhhhiio
oihhhhhhiio
.oillllXio.
..oXXXXXo..
...ooooo...
.....oo....
.....OO....
.....OO....""")}

def desloca(m, dx, dy): return m.transform(m.size, Image.AFFINE, (1, 0, -dx, 0, 1, -dy))
def linha(a, b):
    """Bresenham: a linha sai igual para os mesmos dois pontos, sempre."""
    (x, y), (x1, y1) = a, b; dx, dy = abs(x1 - x), -abs(y1 - y); sx, sy = (1 if x < x1 else -1), (1 if y < y1 else -1); e, r = dx + dy, []
    while True:
        r.append((x, y))
        if (x, y) == (x1, y1): return r
        d = 2 * e
        if d >= dy: e += dy; x += sx
        if d <= dx: e += dx; y += sy

class Folha:
    """Tela do personagem. (CX, CY) é o ponto do chão."""
    T, CX, CY = 96, 48, 74
    def __init__(s): s.im = Image.new('RGBA', (s.T, s.T))
class Grupo:
    """Peças que dividem o mesmo contorno de 1 pixel."""
    def __init__(s, f): s.f, s.im = f, Image.new('RGBA', (f.T, f.T)); s.px = s.im.load()
    def pinta(s, x, y, ch): s.px[s.f.CX + x, s.f.CY + y] = COR[ch]
    def peca(s, linhas, x, y, troca=None):
        for j, l in enumerate(linhas):
            for i, ch in enumerate(l):
                if ch != '.': s.pinta(x + i, y + j, (troca or {}).get(ch, ch))
    def tubo(s, pts, larg, tons):
        """Membro de largura constante ao longo de uma linha quebrada. tons: sombra, base e luz."""
        r, corpo = (larg - 1) // 2, set()
        for a, b in zip(pts, pts[1:]):
            for x, y in linha(a, b): corpo.update((x - r + i, y - r + j) for i in range(larg) for j in range(larg) if larg < 4 or not (i in (0, larg - 1) and j in (0, larg - 1)))
        for x, y in corpo:
            esq, dir_, cima, baixo = ((x + a, y + b) not in corpo for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1)))
            s.pinta(x, y, tons[0] if (dir_ or baixo) and not esq else tons[2] if esq or cima else tons[1])
    def fecha(s, contorno=True, dentro=None):
        """dentro(x, y, cor de baixo) diz a cor do contorno onde ele cai sobre outra peça do corpo; None mantém o preto e '' não desenha."""
        if contorno:
            a = s.im.getchannel('A').point(lambda v: 255 if v > 127 else 0); b = Image.new('L', a.size)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): b = ImageChops.lighter(b, desloca(a, dx, dy))
            k = Image.new('RGBA', a.size, CONTORNO); k.putalpha(b); k.paste(s.im, (0, 0), a)
            if dentro:
                px, pa, pb, base = k.load(), a.load(), b.load(), s.f.im.load(); x0, y0, x1, y1 = b.getbbox()
                for y in range(y0, y1):
                    for x in range(x0, x1):
                        if pb[x, y] and not pa[x, y] and base[x, y][3] and base[x, y] != CONTORNO:
                            c = dentro(x - s.f.CX, y - s.f.CY, base[x, y])
                            if c is not None: px[x, y] = COR[c] if c else (0, 0, 0, 0)
            s.im = k
        s.f.im.alpha_composite(s.im)

SOLTA = {'T': ((-7, -5), (8, -6)), 'F': ((-8, -5), (9, -5)), 'E': ((-8, -6), (7, -5))}     # mãos soltas: direita e esquerda dele
PADRAO = dict(vista='T', corpo=(0, 0), alt=0, incl=0, cab=(0, 0), olhos='aberto', boca='leve', cabelo=(0, 0), cracha=(0, 0), maoD=None, maoE=None,
              peD=None, peE=None, fD='chao', fE='chao', mD='punho', mE='punho', cotD=None, cotE=None, eixoD=None, eixoE=None, frente='', sobre='', prop=None)
APOIO = {'T': ((-3, 1), (4, -1)), 'F': ((-4, 0), (4, 0)), 'E': ((-4, -1), (3, 1))}           # planta dos pés quando parado

@functools.lru_cache(None)
def _cabeca(vista, olhos, boca):
    """Pontos da cabeça sem o preto da borda: quem contorna é o grupo, sempre com 1 pixel."""
    m = cabeca(vista, olhos, boca); vazio = lambda x, y: not (0 <= y < len(m) and 0 <= x < len(m[0])) or m[y][x] == '.'
    return [(x, y, c) for y, l in enumerate(m) for x, c in enumerate(l) if c != '.' and not (c == '#' and any(vazio(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))))]

def heroi(pose, dados=None):
    """Devolve duas imagens de 96 x 96: o personagem e o que passa por cima de um móvel à frente dele ('sobre').
    dados: dicionário que recebe as articulações, para os testes."""
    p = {**PADRAO, **pose}; v = p['vista']; esp, frente = v == 'E', v == 'F'; sx = -1 if esp else 1; F, S = Folha(), Folha(); m = lambda q: (sx * q[0], q[1]); J = {}
    lado = {n: dict(nome=n, pe=m(p['pe' + n] or APOIO[v][k]), fpe=p['f' + n], mao=m(p['mao' + n] or SOLTA[v][k]), fmao=p['m' + n], cot=p['cot' + n], eixo=p['eixo' + n] and m(p['eixo' + n])) for k, n in enumerate('DE')}
    perto, longe = (lado['E'], lado['D']) if esp else (lado['D'], lado['E'])          # 'perto' é o lado da câmera
    cx, cy = p['corpo'][0] * sx, p['corpo'][1]; alt, inc = p['alt'], p['incl']; barra = -8 + cy; topo = barra - 10 - alt
    quadril, ombro = {}, {}
    quadril['p'], quadril['l'] = (-3 + cx, barra - 1), (3 + cx, barra - 1); ombro['p'], ombro['l'] = (-5 + cx + inc, topo + 4), (6 + cx + inc, topo + 3 + frente)
    calca = {COR[c] for c in 'DJV'}
    def bacia(g):
        """O quadril da calça: sai de baixo do casaco e liga as duas pernas."""
        for y in range(barra - 2, barra + 4):
            a, b = (-5, 5) if y < barra + 3 else (-4, 4)
            for x in range(a, b): g.pinta(cx + x, y, 'V' if x == a else 'J' if x < 1 or frente else 'D')
    def perna(l, q, luz):
        g = round((l['pe'][0] - q[0]) / 3.6); q = (q[0] + (min(3, max(0, g)) if l is perto else max(-3, min(0, g))), q[1])          # a bacia gira um pouco com a passada
        des, (gx, gy), (ax, ay) = PES[DE_FRENTE[l['fpe']] if frente else l['fpe']]; X, Y = l['pe'][0] - gx, l['pe'][1] - gy; tor = (X + ax, Y + ay)
        falta = 8.5 - ((tor[0] - q[0]) ** 2 + (tor[1] - q[1]) ** 2) ** .5; dobra = max(0, min(3, round(falta * .6))); jo = (round((q[0] + tor[0]) / 2) + (0 if frente else dobra), round((q[1] + tor[1]) / 2) + (dobra // 2 if tor[1] < q[1] + 4 else 0))
        if not frente and tor[0] <= q[0] - 5 and tor[1] <= q[1] + 3: jo = (round(q[0] + (tor[0] - q[0]) * .2), q[1] + 5)          # perna de trás: a coxa desce e só a canela vai para trás
        g = Grupo(F); g.tubo([q, jo, tor], 4, 'DJV' if luz else 'DDJ'); g.peca(des, X, Y); luz and l is perto or bacia(g); g.fecha(True, lambda x, y, c: ('' if y <= barra + 3 else 'N') if c in calca else None); n = l['nome']; J.update({'pe' + n: l['pe'], 'quadril' + n: q, 'tornozelo' + n: tor})
    def braco(l, o, luz, folha):
        des, (gx, gy) = MAOS[l['fmao']]; mao = l['mao']; dx, dy = l['cot'] or ((-1, 0) if o[0] < cx or not frente else (1, 0)); cot = l['eixo'] or (round((o[0] + mao[0]) / 2 + dx), round((o[1] + mao[1]) / 2 + dy)); g = Grupo(folha)      # 'eixo' trava o cotovelo num ponto
        k = min(1, 2 / max(1, ((mao[0] - cot[0]) ** 2 + (mao[1] - cot[1]) ** 2) ** .5)); punho = tuple(round(b + (a - b) * k) for a, b in zip(cot, mao)); g.tubo([o, cot, punho], 4, 'SCL' if luz else 'SSC'); g.peca(des, mao[0] - gx, mao[1] - gy, None if luz else {'e': 'd', 'd': 'g'}); g.fecha(); n = l['nome']; J.update({'ombro' + n: o, 'mao' + n: mao, 'cotovelo' + n: cot})      # manga até o pulso, com a mesma grossura no braço todo
    fr, so = p['frente'], p['sobre']; pr = p['prop']
    def objeto(camada):
        if pr and pr[4] == camada: nome, mao, ox, oy, _ = pr; d = OBJETOS[nome]; bx, by = lado[mao]['mao'] if mao else (0, 0); g = Grupo(S if camada == 'sobre' else F); g.peca(d, bx + (ox if not esp else -ox - len(d[0]) + 1), by + oy); g.fecha()
    objeto('fundo')
    if longe['nome'] not in fr + so: braco(longe, ombro['l'], frente, F)
    perna(longe, quadril['l'], frente); perna(perto, quadril['p'], True)
    # tronco: estica ou encolhe por linhas inteiras e inclina linha a linha
    lin = list(TRONCO)
    for _ in range(max(0, alt)): lin.insert(5, lin[5])
    for _ in range(max(0, -alt)): lin.pop(5)
    g = Grupo(F); n = len(lin) - 1
    for k, l in enumerate(lin): g.peca([l], -7 + cx + round(inc * (1 - k / n)), topo + k)
    g.fecha(True, lambda x, y, c: 'M' if y > barra and c in calca else None); g = Grupo(F); bx = (1 if not frente else -2) + cx + round(inc * .5); c, cz = p['cracha'][0] * sx, p['cracha'][1]          # a barra do casaco faz sombra na calça, sem linha preta
    for a in ((bx - 1, topo + 2), (bx + 4, topo + 2)): [g.pinta(x, y, 't') for x, y in linha(a, (bx + 1 + c + (a[0] > bx), topo + 6 + cz))]
    g.peca(CRACHA, bx + c, topo + 6 + cz); g.fecha(False); objeto('corpo')
    if perto['nome'] not in fr + so: braco(perto, ombro['p'], True, F)
    # cabeça: as linhas de cima do cabelo chegam depois
    hx, hy = (-13 if frente else -12) + cx + inc + p['cab'][0] * sx, topo - 23 + p['cab'][1]; g = Grupo(F)
    tx, ty = p['cabelo']
    for x, y, ch in _cabeca('F' if frente else 'T', p['olhos'], p['boca']):
        X, Y = hx + x - round(tx * sx * max(0, 5 - y) / 5), hy + y
        if y > 3 or ty == 0: (ty > 0 and y == 4) or g.pinta(X, Y, ch)
        else: g.pinta(X, Y + ty, ch); ty < 0 and y == 3 and g.pinta(X, Y, ch)
    g.fecha(); J['cabeca'] = (hx + (13 if frente else 12), hy + 13); objeto('meio')
    for l, o in ((longe, ombro['l']), (perto, ombro['p'])):
        if l['nome'] in fr: braco(l, o, True, F)
        if l['nome'] in so: braco(l, o, l is perto, S)
    objeto('frente'); objeto('sobre')
    if dados is not None: dados.update({k: (sx * q[0], q[1]) for k, q in J.items()})
    vira = lambda im: desloca(im.transpose(Image.FLIP_LEFT_RIGHT), 1, 0) if esp else im      # o espelho mantém o ponto do chão na mesma coluna
    return vira(F.im), vira(S.im) if so or pr and pr[4] == 'sobre' else None
