"""Atuação: transforma um roteiro em quadros, com os pés presos no chão.

O tempo é contado em quadros, 25 por segundo. O mundo é medido em unidades inteiras: uma em x desce para a direita,
uma em y desce para a esquerda. Cada passo tem um ponto de apoio fixo no mundo, e o corpo passa por cima dele.
"""
import functools, heapq, math
from heroi import heroi, SOLTA, Folha, ALCANCE_BRACO

PERNA = 3                                                                               # as poses são medidas com o corpo 3 pixels mais baixo: isto alonga as pernas e sobe todo o resto
tela = lambda x, y: (x - y, (x + y) // 2)                                              # mundo -> pixels, sempre inteiro
RUMO = {(1, 0): 'T', (0, 1): 'E', (1, 1): 'F'}                                         # direção do trecho -> vista
LADO = {'T': ((0, 3), (0, -3)), 'E': ((-3, 0), (3, 0)), 'F': ((-2, 2), (2, -2))}        # onde pisam o pé direito e o esquerdo
prende = lambda v, a=0., b=1.: max(a, min(b, v))
mist = lambda a, b, u: a + (b - a) * u
CURVAS = {'suave': lambda u: u * u * (3 - 2 * u), 'acelera': lambda u: u * u, 'freia': lambda u: 1 - (1 - u) ** 2, 'reta': lambda u: u,
          'passa': lambda u: 1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2}               # 'passa': vai além do alvo e volta
def inteiro(v): return tuple(math.floor(q + .5) for q in v) if isinstance(v, tuple) else math.floor(v + .5)
def mistura(a, b, u): return tuple(mist(p, q, u) for p, q in zip(a, b)) if isinstance(a, tuple) else mist(a, b, u)

class Rota:
    """Linha quebrada só com trechos em x, em y ou na diagonal."""
    def __init__(s, pts):
        s.t, s.L = [], 0
        for (a, b), (c, d) in zip(pts, pts[1:]):
            n = max(abs(c - a), abs(d - b)); r = ((c > a) - (c < a), (d > b) - (d < b)); assert r in RUMO and (c - a, d - b) == (r[0] * n, r[1] * n), (a, b, c, d); s.t.append((s.L, n, a, b, r)); s.L += n
    def trecho(s, d): return next((t for t in s.t if d <= t[0] + t[1]), s.t[-1])
    def em(s, d): d = prende(d, 0, s.L); t = s.trecho(d); k = d - t[0]; return t[2] + t[4][0] * k, t[3] + t[4][1] * k, RUMO[t[4]]
def ritmo(rota, vmax=4, curva=2):
    """Velocidade de cada quadro: muda no máximo 1 por vez, freia nas curvas e chega exatamente no fim. Em velocidade par a posição na tela é inteira, sem tremer."""
    lim = lambda d: curva if rota.trecho(d)[4] == (1, 1) else vmax; fila, visto = [(0, 0, 0, ())], set()
    while fila:
        custo, d, v, hist = heapq.heappop(fila)
        if (d, v) in visto: continue
        visto.add((d, v))
        if d == rota.L and v <= 1: return list(hist)
        for w in (v - 1, v, v + 1):
            if 1 <= w <= vmax and d + w <= rota.L and w <= lim(d + w) and w <= lim(d + 1): heapq.heappush(fila, (custo + 1 + .15 * (w % 2) + .1 * abs(w - v), d + w, w, hist + (w,)))
@functools.lru_cache(None)
def quique(q): return next(mist(y0, y1, (q - x0) / (x1 - x0)) for (x0, y0), (x1, y1) in zip(QUIQUE, QUIQUE[1:]) if q <= x1)
QUIQUE = [(0, 1), (.3, 1), (.45, 0), (.65, 0), (.8, 1), (1, 1)]     # sobe e desce do corpo em um passo: baixo no contato, alto quando uma perna passa pela outra

ACENO = ((14, -22), (15, -21), (16, -20))                 # as três posições da mão esquerda no aceno, visto de frente
class Ator:
    def __init__(s, x, y, vista='T', **m):
        s.x, s.y, s.q, s.marcas = x, y, [], {}
        s.p = dict(vista=vista, corpo=(0, 0), alt=0, incl=0, cab=(0, 0), olhos='aberto', boca='leve', cabelo=(0, 0), cracha=(0, 0), maoD=SOLTA[vista][0], maoE=SOLTA[vista][1], mD='punho', mE='punho', cotD=None, cotE=None, eixoD=None, eixoE=None, fD='chao', fE='chao', frente='', sobre='', prop=None); s.p.update(m)
        s.pes = {n: (x + LADO[vista][k][0], y + LADO[vista][k][1]) for k, n in enumerate('DE')}; s.alto = dict(D=0, E=0); s.ar = 0
    def marca(s, nome, atraso=0): s.marcas[nome] = len(s.q) + atraso
    def rel(s, x, y, z=0): a, b = tela(x, y); c, d = tela(s.x, s.y); return a - c, b - d - z                  # ponto do mundo visto do personagem
    def grava(s): s.q.append(dict(p={k: inteiro(v) if isinstance(v, (int, float, tuple)) and k != 'prop' else v for k, v in s.p.items()}, x=s.x, y=s.y, pes=dict(s.pes), alto=dict(s.alto), ar=s.ar))
    def atua(s, n, pulo=None, **trilhas):
        """n quadros de atuação. Cada trilha é uma lista de chaves (quadro, valor[, curva[, arco]]): números e pares passam de uma chave para a outra; desenhos trocam no quadro.
        Trilhas com tempos diferentes fazem as partes do corpo chegarem em momentos diferentes. pulo: (quadro em que sai, quadro em que volta, altura)."""
        ini = dict(s.p)
        for f in range(1, n + 1):
            for canal, chaves in trilhas.items():
                antes = (0, ini[canal]); 
                for c in chaves:
                    t, val = c[0], c[1]; num = isinstance(val, (int, float, tuple)) and canal != 'prop' and antes[1] is not None
                    if not num:
                        if f >= t: s.p[canal] = val
                    elif f >= t: s.p[canal] = val
                    elif f > antes[0]:
                        u = (f - antes[0]) / (t - antes[0]); v = mistura(antes[1], val, CURVAS[c[2] if len(c) > 2 else 'suave'](u))
                        if len(c) > 3: v = (v[0], v[1] - c[3] * math.sin(math.pi * u))
                        s.p[canal] = v; break
                    antes = (t, val)
            if pulo:
                a, b, h = pulo; u = (f - a) / (b - a); z = round(4 * h * u * (1 - u)) if 0 < u < 1 else 0; s.alto = dict(D=z, E=z); s.ar = z > 0; cx, cy = s.p['corpo']; s.p['corpo'] = (cx, cy - z); s.p['fD'] = s.p['fE'] = 'ar' if z > 1 else 'chao'; s.grava(); s.p['corpo'] = (cx, cy)
            else: s.grava()
        s.alto, s.ar = dict(D=0, E=0), 0
    def firma_bracos(s):
        """O braço tem um tamanho só: se a mão foi pedida mais longe do que ele alcança, ela para no alcance, na mesma direção."""
        for q in s.q:
            d = {}; desenha(q, d)
            for m in 'DE':
                o, h = d['ombro' + m], d['mao' + m]; n = math.dist(o, h)
                if n > ALCANCE_BRACO:
                    k = ALCANCE_BRACO / n
                    while True:
                        p = inteiro((o[0] + (h[0] - o[0]) * k, o[1] + (h[1] - o[1]) * k))
                        if math.dist(o, p) <= ALCANCE_BRACO: break
                        k -= .02
                    q['p']['mao' + m] = p
        return s
    def espera(s, n, pisca=None, **trilhas):
        """Parado, mas vivo: respira (ombros e cabeça descem 1 pixel e voltam) e pisca."""
        if pisca is not None: o = s.p['olhos']; trilhas['olhos'] = [(pisca, 'meio'), (pisca + 1, 'fecha'), (pisca + 3, 'meio'), (pisca + 4, o)]
        for f in range(1, n + 1): s.respiro = getattr(s, 'respiro', 0) + 1
        s.atua(n, **trilhas)
    def junta(s, nome):
        """Onde está uma articulação (por exemplo 'cotoveloE') na pose atual."""
        d = {}; desenha(dict(p={k: inteiro(v) if isinstance(v, (int, float, tuple)) and k != 'prop' else v for k, v in s.p.items()}, x=s.x, y=s.y, pes=s.pes, alto=s.alto, ar=0), d); return d[nome]
    def leva_braco(s, n, m1, lado='E', **trilhas):
        """Leva a mão até m1 em arco: o braço inteiro gira em volta do ombro, sem mudar de tamanho."""
        o, m0 = s.junta('ombro' + lado), s.p['mao' + lado]; polar = lambda m: (math.dist(o, m), math.degrees(math.atan2(o[1] - m[1], m[0] - o[0]))); (r0, a0), (r1, a1) = polar(m0), polar(m1)
        a0 += 360 * (a1 - a0 > 180) - 360 * (a0 - a1 > 180); k0 = len(s.q); s.atua(n, **trilhas)
        for f in range(1, n + 1): u = CURVAS['suave'](f / n); r, g = mist(r0, r1, u), math.radians(mist(a0, a1, u)); s.q[k0 + f - 1]['p']['mao' + lado] = inteiro((o[0] + r * math.cos(g), o[1] - r * math.sin(g)))
        s.p['mao' + lado] = m1
    def ergue_braco(s, n, lado='E', **trilhas):
        """Sobe o braço para acenar, e a cabeça se inclina para o outro lado."""
        sg = 1 if lado == 'E' else -1; s.leva_braco(n, (sg * ACENO[0][0], ACENO[0][1]), lado, **{'m' + lado: [(n - 2, 'aberta')]}, **trilhas)
        for q, dx in zip(s.q[-2:], (1, 2)): q['p']['cab'] = (-sg * dx, q['p']['cab'][1])
    def acena(s, n, lado='E', **trilhas):
        """Aceno em três poses firmes: segura nas pontas e passa rápido pelo meio. O braço gira a partir do ombro, sem mudar de tamanho, e a cabeça balança junto."""
        k0, sg = len(s.q), 1 if lado == 'E' else -1; s.atua(n, **trilhas)
        for f in range(n):
            c = f % 16; k = 0 if c < 6 else 1 if c < 8 else 2 if c < 14 else 1; x, y = ACENO[k]; p = {'mao' + lado: (sg * x, y), 'm' + lado: 'aberta' if k < 2 else 'aberta_fora'}; s.p.update(p); q = s.q[k0 + f]['p']; q.update(p); q['cab'] = (-sg * 2, q['cab'][1] + (c in (6, 7, 14, 15)))
    def baixa_braco(s, n, lado='E', **trilhas):
        """Volta do aceno para o braço solto, pelo mesmo arco."""
        sg = 1 if lado == 'E' else -1; s.leva_braco(n, SOLTA[s.p['vista']]['DE'.index(lado)], lado, **{'m' + lado: [(n // 2, 'punho')]}, **trilhas); q = s.q[-n]['p']; q['cab'] = (-sg, q['cab'][1])
    def vira(s, vista, n=4):
        """Vira no lugar: um pé de cada vez se ajeita, e o olho pisca na virada."""
        olho, de = s.p['olhos'], s.p['vista']; ordem = 'DE' if (de, vista) in (('T', 'F'), ('F', 'E')) else 'ED'; m0 = s.p['maoD'], s.p['maoE']; tot = 2 * n
        for k, nome in enumerate(ordem):
            i = 'DE'.index(nome); a, b = s.pes[nome], (s.x + LADO[vista][i][0], s.y + LADO[vista][i][1])
            for f in range(1, n + 1):
                g = k * n + f; u = CURVAS['suave'](f / n); s.pes[nome] = inteiro(mistura(a, b, u)); s.alto[nome] = 0 if f == n else (1, 2, 1)[min(2, f - 1)]; s.p['f' + nome] = 'chao' if f == n else 'ar'
                if g == n: s.p['vista'] = vista
                s.p['olhos'] = 'fecha' if n - 1 <= g <= n + 1 else 'meio' if g in (n - 2, n + 2) else olho
                if g < n: s.p['corpo'] = (0, 0)
                else: s.p.update(maoD=mistura(SOLTA[vista][0], SOLTA[vista][0], 1), maoE=SOLTA[vista][1], corpo=(0, 1 if g < n + 2 else 0))
                s.grava()
        s.p['olhos'] = olho
    def anda(s, *pts, pe='E', cad=7, vmax=2, maos=None, incl=1):
        """Caminha por uma rota, sempre com um pé no chão. Cada pé pousa num ponto fixo do mundo, fica preso enquanto o corpo passa por cima e só sai de lá na ponta.
        cad: quadros por passo. maos: posição fixa das duas mãos, para quando ele empurra alguma coisa."""
        R = Rota([(s.x, s.y), *pts]); V = ritmo(R, vmax, 1); i = V.index(2); V[i:i + 1] = [1, 1]; i = len(V) - 1 - V[::-1].index(2); V[i:i + 1] = [1, 1]; S = [0]; [S.append(S[-1] + v) for v in V]; n = len(V); em = lambda t: mist(S[int(prende(t, 0, n))], S[int(prende(t + 1, 0, n))], t % 1); outro = {'D': 'E', 'E': 'D'}
        def base(d, nome): vis = R.em(d)[2]; return LADO[vis]['DE'.index(nome)] if d >= R.L or vis == 'F' else (0, 0)      # de lado, os pés pisam na linha do corpo; de frente, separados
        def pisa(d, nome, a=None):
            x, y, vis = R.em(d); o = a or base(d, nome); return inteiro((x + o[0], y + o[1]))
        # contatos: quadro em que o pé pousa, distância do apoio e pé. O apoio fica onde o corpo vai estar no meio do passo.
        def alvo(c): tr = R.trecho(em(c)); d = round(em(c + cad / 2)); return min(d, tr[0] + tr[1] + 2) if tr[4] == (1, 1) else d      # de frente, não pisa já na direção seguinte
        c0, cN = 4, n - 2; K = max(1, math.ceil((cN - c0) / cad)); cont, nome = [], pe
        for k in range(K + 1): c = round(mist(c0, cN, k / K)); cont.append((c, R.L if k == K else alvo(c), nome)); nome = outro[nome]
        fim = n + 5; cont.append((fim, R.L, nome)); plano = {}
        for m in 'DE':
            ap = [(-9, 0)] + [(c, d) for c, d, q in cont if q == m]; tr = []
            for i, (c, d) in enumerate(ap): prox = next((e for e, _, q in cont if q != m and e > c), 9999); tr.append((c, 9999 if i + 1 == len(ap) else 0 if c < 0 and m == pe else prox, d))      # só levanta depois que o outro pousou
            plano[m] = tr
        vis0, m0, corpo0, incl0 = s.p['vista'], (s.p['maoD'], s.p['maoE']), s.p['corpo'], s.p['incl']; ant = corpo0[1]; ini = dict(s.pes); r = lambda v: math.floor(v + .5)
        def fase(t):
            """Passo em que está (0 a 1), pé da frente (1: direito) e força do balanço."""
            k = max([i for i, c in enumerate(cont) if c[0] <= t] or [-1]); a = cont[k][0] if k >= 0 else -1; b = cont[k + 1][0] if k + 1 < len(cont) else a + cad
            return prende((t - a) / (b - a)), (1 if cont[k][2] == 'D' else -1) if k >= 0 else (-1 if pe == 'D' else 1), prende(t / 5) * prende((fim - t) / 7)
        for t in range(1, fim + 1):
            s.x, s.y, vis = R.em(S[min(t, n)]); q, sg, forca = fase(t); bob = quique(q) * (forca > .5)
            for m in 'DE':
                c, solta, d = max((v for v in plano[m] if v[0] <= t), key=lambda v: v[0])
                if t <= solta: s.pes[m] = pisa(d, m) if c > 0 else ini[m]; s.alto[m] = 0; s.p['f' + m] = 'ponta' if solta - 1 <= t <= solta and c >= 0 else 'chao'
                else:
                    c1, _, d1 = min((v for v in plano[m] if v[0] > t), key=lambda v: v[0]); w = (t - solta) / (c1 - solta); g = .4 * w + .6 * CURVAS['suave'](w); la, lb = base(d, m), base(d1, m); la = la if c > 0 else tuple(i - j for i, j in zip(ini[m], R.em(0)[:2])); longo = d1 - d > 12
                    s.pes[m] = pisa(mist(d, d1, g), m, mistura(la, lb, g)); s.alto[m] = max(1, r((2.2 if longo else 1.4) * math.sin(math.pi * w ** 1.25))) if t < c1 else 0; s.p['f' + m] = 'chao' if t == c1 or not longo else 'ponta' if w < .4 else 'ar' if w < .8 else 'chao'
            q1, s1, _ = fase(t - 1); bal = s1 * math.cos(math.pi * q1) * forca                 # o braço responde um quadro depois da perna
            (mD, cD), (mE, cE) = ((maos[0], (-1, 2)), (maos[1], (0, 1))) if maos else bracos(vis, -bal, bal, 1); u = CURVAS['suave'](prende(t / 5))
            if u < 1 and vis == vis0: mD, mE = mistura(m0[0], mD, u), mistura(m0[1], mE, u)
            cy = mist(corpo0[1], bob, u); dc = int(prende(r(ant) - r(cy), -1, 1)); s.ar = 0
            s.p.update(vista=vis, corpo=(0, cy), alt=0, incl=mist(incl0, incl if maos or t < n - 2 else 0, u), cab=(0, dc), maoD=mD, maoE=mE, cotD=cD, cotE=cE, cabelo=(0, 0), cracha=(0 if vis == 'F' or maos else r(-.8 * bal), 0)); ant = cy; s.grava(); s.q[-1]['anda'] = True
        s.p.update(cotD=None, cotE=None, fD='chao', fE='chao', cab=(0, 0), cabelo=(0, 0), cracha=(0, 0)); v = SOLTA[s.p['vista']]
        if maos: s.p.update(maoD=maos[0], maoE=maos[1], corpo=(0, 0)); return
        s.atua(5, corpo=[(2, (0, 1)), (5, (0, 0))], incl=[(4, 0)], maoD=[(5, v[0])], maoE=[(5, v[1])])
def bracos(vis, fd, fe, forca):
    """Mão e cotovelo de cada lado no balanço da caminhada: um pêndulo a partir do ombro. f vai de -1 (atrás) a 1 (na frente)."""
    perto = lambda f: ((-6.5 + 3.5 * f, -5.6 - .3 * f - .8 * f * f), (-1 - .4 * f, .6 + .6 * max(0, f))); longe = lambda f: ((8 + 3 * f, -6.6 - .3 * f - .8 * f * f), (-.6, .6 + .6 * max(0, f)))
    if vis == 'F': r = ((-8 + max(0, fd), -6 - 1.6 * max(0, fd)), (-1, 0)), ((9 - max(0, fe), -6 - 1.6 * max(0, fe)), (1, 0))
    elif vis == 'T': r = perto(fd), longe(fe)
    else: r = tuple(((-m[0], m[1]), c) for m, c in (longe(fd), perto(fe)))                # espelho; o cotovelo já é dado na vista espelhada
    return tuple((mistura(tuple(map(float, SOLTA[vis][i])), m, forca), c) for i, (m, c) in enumerate(r))

_feitos = {}
def desenha(q, dados=None):
    """Imagens do quadro (corpo e o que passa por cima do móvel) e o canto onde colar, dado o chão em pixels do mundo."""
    X, Y = tela(q['x'], q['y']); p = dict(q['p'])
    for m in 'DE': a, b = tela(*q['pes'][m]); p['pe' + m] = (a - X, b - Y - q['alto'][m] + PERNA)
    ch = tuple(sorted(p.items()))
    if ch not in _feitos or dados is not None: d = {}; _feitos[ch] = heroi(p, d); dados is not None and dados.update(d)
    return (*_feitos[ch], X - Folha.CX, Y - Folha.CY - PERNA)
