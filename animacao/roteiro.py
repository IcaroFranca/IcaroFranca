"""O roteiro do filme: o que o personagem faz em cada uma das cinco paradas, em quadros (25 por segundo).

As marcas (a.marca) dizem ao mundo quando a mão encosta em cada coisa: o botão só desce no quadro do toque.
"""
from ator import Ator, SOLTA, Rota, ritmo

PARADAS = [(50, 92), (188, 92), (262, 226), (400, 238), (442, 294)]
ESTEIRA = [52, 200, 432, 552, 724]                                  # onde o item para, em unidades de esteira
BOTAO, ALAVANCA, MESA = (54, 79, 9, 7, 13), (402, 225, 9, 7, 11), (267, 216, 13, 13, 14)          # x, y, largura, fundo, altura
def viagem(i):
    """Quanto a esteira andou a cada quadro, da parada i para a seguinte."""
    o, d = [], 0
    for v in ritmo(Rota([(0, 0), (ESTEIRA[i + 1] - ESTEIRA[i], 0)]), 4 if i == 3 else 2): d += v; o.append(d)
    return o

def impulso(a, n=7, **t):
    """Antecipação da caminhada: joga o peso para trás antes de sair."""
    v = a.p['vista']; s = -1 if v == 'E' else 1; d, e = SOLTA[v]
    a.atua(n, corpo=[(n - 3, (0, 1)), (n, (0, 0))], alt=[(n, 0)], incl=[(n - 3, -1), (n, 0)], maoD=[(n - 1, (d[0] - 1 * s, d[1] + 1))], maoE=[(n - 1, (e[0] - 1 * s, e[1] + 1))], cabelo=[(n - 3, (0, 1)), (n, (0, 0))], **t)

def sgc(a):
    # lê a planilha, tem a ideia, arma o arremesso e solta
    a.p.update(prop=('planilha', 'D', 0, -5, 'corpo'), maoD=(-4, -9), maoE=(12, -11), olhos='baixo', boca='serio')
    a.atua(20, maoD=[(6, (-4, -9)), (9, (-4, -10)), (17, (-4, -10)), (20, (-4, -9))], maoE=[(6, (12, -11)), (9, (12, -12)), (17, (12, -12)), (20, (12, -11))], olhos=[(5, 'fecha'), (7, 'baixo'), (13, 'meio'), (14, 'aberto')], boca=[(15, 'leve')], cab=[(13, (0, 0)), (16, (0, -1)), (20, (0, 0))])
    a.atua(9, corpo=[(7, (-1, 2)), (9, (-1, 2))], alt=[(6, -1)], incl=[(7, -2), (9, -2)], maoD=[(7, (-11, -6)), (9, (-12, -6))], maoE=[(7, (5, -7)), (9, (4, -7))], cabelo=[(7, (0, 1)), (9, (0, 0))], boca=[(4, 'serio')], fE=[(5, 'chao')])
    a.atua(5, corpo=[(5, (0, -1), 'acelera')], alt=[(5, 1, 'acelera')], incl=[(5, 3, 'acelera')], maoD=[(5, (6, -14), 'acelera', -2)], maoE=[(5, (18, -18), 'acelera', -2)], boca=[(3, 'aberta')], fD=[(5, 'ponta')], cracha=[(2, (-1, 0)), (5, (1, 0))])
    a.marca('solta'); a.p.update(prop=None, mD='aberta', mE='aberta')
    a.atua(12, maoD=[(3, (8, -16), 'freia'), (12, (-7, -6), 'suave')], maoE=[(3, (19, -22), 'freia'), (7, (18, -22)), (12, (17, -23))], incl=[(3, 3), (10, 0)], corpo=[(3, (0, -1)), (9, (0, 0))], alt=[(4, 1), (9, 0)], fD=[(5, 'chao')], mD=[(8, 'punho')], mE=[(9, 'aperta')], boca=[(9, 'leve')], cracha=[(4, (0, 0))])
    # mão no alto, na ponta do pé, e aperta o botão
    a.atua(5, maoE=[(4, (16, -26)), (5, (16, -26))], corpo=[(4, (0, -1))], alt=[(4, 1)], incl=[(4, -1)], fD=[(3, 'ponta')], fE=[(3, 'ponta')], boca=[(2, 'serio')])
    a.atua(3, maoE=[(3, (18, -15), 'acelera')], corpo=[(3, (0, 2), 'acelera')], alt=[(3, -1)], incl=[(3, 2)], fD=[(3, 'chao')], fE=[(3, 'chao')], maoD=[(3, (-10, -9))], cabelo=[(2, (0, -1))]); a.marca('aperta', -1)
    a.atua(4, cabelo=[(1, (0, 1)), (4, (0, 0))], maoE=[(1, (18, -14), 'reta')])
    a.atua(5, corpo=[(4, (0, 1))], alt=[(4, 0)], incl=[(5, 1)], maoD=[(5, (-8, -7))], olhos=[(1, 'aberto')])
    a.marca('bate', 1)          # a prensa cai: o chão treme e ele sente
    a.atua(7, pulo=(0, 6, 3), olhos=[(1, 'fecha'), (4, 'aberto')], boca=[(1, 'oh')], maoE=[(3, (17, -20), 'freia'), (7, (11, -9))], maoD=[(3, (-10, -11), 'freia'), (7, (-7, -6))], corpo=[(1, (0, 0))], incl=[(3, -1), (7, 0)], cabelo=[(2, (0, 1)), (4, (0, -1)), (7, (0, 0))], cracha=[(2, (0, -1)), (6, (0, 0))])
    a.p.update(mE='punho', fD='chao', fE='chao')
    a.atua(6, corpo=[(2, (0, 2), 'freia'), (6, (0, 0))], alt=[(2, -1), (6, 0)], maoE=[(6, (8, -7))], cabelo=[(2, (0, 1)), (5, (0, 0))], boca=[(4, 'leve')])
    a.atua(17, olhos=[(5, 'meio'), (6, 'feliz')], boca=[(6, 'sorriso')], cab=[(6, (0, -1)), (9, (0, 1)), (12, (0, 0))], incl=[(7, 1), (17, 1)], maoD=[(8, (-8, -7)), (17, (-7, -6))])
    impulso(a, 7, olhos=[(1, 'aberto')], boca=[(1, 'leve')])

def portal(a):
    # a mão some atrás das costas e volta com o tablet, em três desenhos: de lado, virando e deitado
    a.atua(5, maoE=[(5, (1, -9))], incl=[(5, -1)], olhos=[(3, 'aberto')])
    a.p['prop'] = ('tablet_lado', 'E', -1, -6, 'fundo')
    a.atua(6, maoE=[(3, (12, -9), 'reta'), (5, (16, -10), 'freia'), (6, (15, -10))], incl=[(6, 1)], prop=[(4, ('tablet_vira', 'E', -4, -7, 'fundo')), (6, ('tablet', 'E', -7, -5, 'corpo'))], maoD=[(6, (-4, -9))], olhos=[(5, 'baixo')])
    a.atua(5, maoE=[(5, (13, -9))], prop=[(2, ('tablet', 'E', -9, -5, 'corpo')), (4, ('tablet', 'E', -11, -5, 'corpo'))], maoD=[(5, (1, -17))], olhos=[(1, 'baixo')])
    def toque(nome, x, espera):
        a.atua(3, maoD=[(1, (x - 3, -18)), (3, (x, -14), 'acelera')]); a.marca(nome, -1); a.atua(2, maoE=[(1, (13, -8)), (2, (13, -8))], cab=[(1, (0, 1))]); a.atua(3, maoD=[(3, (x - 2, -17), 'freia')], maoE=[(2, (13, -9))], cab=[(3, (0, 0))])
        if espera: a.atua(espera, maoD=[(espera // 2, (x - 3, -17)), (espera, (x - 3, -16))])
    toque('toque1', 4, 3); toque('toque2', 6, 0)
    a.atua(20, olhos=[(2, 'meio'), (3, 'aberto'), (12, 'meio'), (13, 'fecha'), (15, 'meio'), (16, 'aberto')], cab=[(4, (1, -1)), (17, (1, 0)), (20, (0, 0))], incl=[(6, 2), (20, 1)], boca=[(4, 'fala'), (7, 'leve'), (10, 'fala'), (13, 'leve')], maoD=[(6, (1, -13)), (20, (1, -15))])
    a.p['olhos'] = 'baixo'; toque('toque3', 5, 0)
    a.atua(15, olhos=[(2, 'meio'), (3, 'feliz')], boca=[(3, 'sorriso')], cab=[(5, (0, -1)), (8, (0, 1)), (11, (0, 0))], maoD=[(9, (-7, -6))], incl=[(8, 0)])
    # guarda o tablet pelo mesmo caminho
    a.atua(8, olhos=[(1, 'meio'), (2, 'aberto')], boca=[(3, 'leve')], maoE=[(3, (16, -10)), (6, (12, -9)), (8, (1, -9), 'reta')], prop=[(1, ('tablet', 'E', -9, -5, 'corpo')), (2, ('tablet', 'E', -7, -5, 'corpo')), (3, ('tablet_vira', 'E', -4, -7, 'fundo')), (5, ('tablet_lado', 'E', -1, -6, 'fundo'))])
    a.p['prop'] = None; a.atua(4, maoE=[(4, SOLTA['T'][1])]); impulso(a)

def focco(a):
    # mãos no teclado: o esquerdo e o direito se alternam, com pausas irregulares, como quem digita de verdade
    a.atua(6, maoD=[(6, (8, -10), 'suave', 3)], maoE=[(5, (13, -12), 'suave', 3)], incl=[(6, 2)], corpo=[(6, (0, 1))], olhos=[(2, 'meio'), (3, 'baixo')], boca=[(3, 'serio')], mD=[(3, 'aperta')], mE=[(3, 'aperta')], sobre=[(2, 'DE')])
    a.marca('digita'); D, E = [(0, (8, -10))], [(0, (13, -12))]; teclas = [(2, 'D', 0), (4, 'E', 1), (6, 'D', 1), (9, 'E', 0), (11, 'D', -1), (13, 'E', 2), (15, 'D', 0), (19, 'E', 1), (21, 'D', 1), (23, 'E', 0), (26, 'D', 0), (28, 'E', 1), (30, 'D', -1)]
    for t, m, x in teclas: L, X, Y = (D, 8 + x, -8) if m == 'D' else (E, 13 + x, -10); L += [(max(t - 1, L[-1][0]), (X, Y - 3)), (t, (X, Y)), (t + 1, (X, Y)), (t + 2, (X, Y - 2))]
    a.teclas = [(len(a.q) + t - 1, x) for t, m, x in teclas]
    a.atua(33, maoD=[k for k in D if k[0]], maoE=[k for k in E if k[0]], cab=[(8, (0, 0)), (9, (0, 1)), (12, (0, 1)), (13, (0, 0)), (22, (0, 0)), (23, (0, 1)), (27, (0, 0))], olhos=[(16, 'meio'), (17, 'aberto'), (20, 'meio'), (21, 'baixo')])
    # confere, ergue a mão e bate o ENTER
    a.atua(8, maoE=[(6, (15, -26), 'suave'), (8, (15, -26))], maoD=[(6, (6, -8))], olhos=[(1, 'meio'), (2, 'aberto')], corpo=[(6, (0, -1))], alt=[(6, 1)], incl=[(6, 0)], boca=[(5, 'aberta')])
    a.atua(4, maoE=[(4, (14, -10), 'acelera')], corpo=[(4, (0, 2), 'acelera')], alt=[(4, -1)], incl=[(4, 3)], cabelo=[(3, (0, -1))]); a.marca('enter', -1)
    a.atua(5, cabelo=[(1, (0, 1)), (4, (0, 0))], boca=[(2, 'serio')])
    # espera batendo o pé, de olho na torre
    s = SOLTA['T']; a.atua(8, maoD=[(8, s[0], 'suave', 2)], maoE=[(7, s[1], 'suave', 2)], corpo=[(6, (0, 0))], alt=[(6, 0)], incl=[(7, -1)], mD=[(4, 'punho')], mE=[(4, 'punho')], sobre=[(5, 'D'), (6, '')], olhos=[(1, 'aberto')], boca=[(4, 'leve')])
    pe = [(t, 'calcanhar' if k % 2 == 0 else 'chao') for k, t in enumerate((2, 5, 8, 11, 14, 17))]
    a.atua(20, fD=pe, cab=[(2, (0, 0)), (4, (0, -1)), (18, (0, -1)), (20, (0, 0))], olhos=[(9, 'meio'), (10, 'fecha'), (12, 'meio'), (13, 'aberto')]); a.marca('pronto')
    a.atua(13, olhos=[(3, 'meio'), (4, 'feliz')], boca=[(3, 'sorriso')], cab=[(4, (0, -1)), (7, (0, 1)), (10, (0, 0))], incl=[(6, 1)], corpo=[(4, (0, -1)), (7, (0, 1)), (10, (0, 0))]); impulso(a, 7, olhos=[(1, 'aberto')], boca=[(2, 'leve')])

def sgq(a):
    # segura a alavanca, joga o peso para trás e puxa: a mão e o punho da alavanca andam juntos
    a.atua(8, maoE=[(7, (21, -17), 'suave', 3)], incl=[(7, 4)], maoD=[(8, (-10, -8))], boca=[(4, 'serio')]); a.marca('pega')
    a.atua(5, maoE=[(5, (22, -16))], incl=[(5, 5)], corpo=[(5, (0, 1))], alt=[(4, -1)])
    a.atua(5, maoE=[(1, (21, -18), 'reta'), (2, (18, -19), 'reta'), (3, (14, -19), 'reta'), (4, (10, -17), 'reta'), (5, (7, -14), 'reta')], incl=[(5, -3)], corpo=[(5, (-1, 2))], alt=[(5, -1)], olhos=[(2, 'fecha')], maoD=[(5, (-12, -7))], cabelo=[(3, (1, 0))]); a.marca('trava', -1)
    a.atua(5, cabelo=[(1, (0, 1)), (4, (0, 0))]); a.marca('monta')
    a.atua(8, pulo=(1, 6, 2), olhos=[(3, 'aberto')], boca=[(1, 'oh')], corpo=[(1, (0, 0)), (5, (0, 0)), (6, (0, 1)), (7, (0, 1)), (8, (0, 0))], alt=[(2, 0)], incl=[(4, -1)], maoE=[(8, (1, -5))], maoD=[(4, (-10, -10)), (8, (-7, -6))], cracha=[(3, (0, -1)), (7, (0, 0))]); a.marca('larga', -7)
    a.p.update(fD='chao', fE='chao')
    # tira a lupa de trás das costas e inspeciona
    a.p['prop'] = ('lente', 'E', -5, -11, 'fundo'); a.atua(7, maoE=[(4, (13, -10), 'reta'), (7, (16, -15), 'freia')], boca=[(3, 'leve')], incl=[(7, 0)])
    a.p.update(prop=('lente', 'E', -5, -12, 'meio')); a.atua(5, maoE=[(5, (11, -15))], cotE=[(1, (0, 0)), (5, (3, 3))], frente=[(3, 'E')], olhos=[(4, 'meio')], incl=[(5, 2)], prop=[(4, ('lupa', 'E', -6, -12, 'meio'))]); a.marca('olha')
    a.atua(28, olhos=[(1, 'fecha')], boca=[(3, 'serio')], incl=[(6, 3), (10, 3), (16, 2), (22, 3), (28, 3)], maoE=[(6, (12, -15)), (12, (12, -14)), (18, (11, -15)), (24, (12, -15))], cab=[(8, (0, 1)), (15, (0, 0)), (22, (0, 1)), (28, (0, 0))])
    a.atua(5, prop=[(1, ('lente', 'E', -5, -12, 'meio'))], olhos=[(1, 'meio'), (2, 'aberto')], maoE=[(5, (16, -15))], cotE=[(5, (0, 0))], incl=[(5, 0)], boca=[(2, 'leve')]); a.p.update(frente='', cotE=None)
    a.atua(12, olhos=[(1, 'meio'), (2, 'feliz')], boca=[(1, 'sorriso')], cab=[(4, (0, -1)), (7, (0, 1)), (10, (0, 0))], maoE=[(5, (17, -17)), (12, (16, -15))])
    a.marca('anda4', -8); a.p['prop'] = ('lente', 'E', -5, -12, 'fundo'); a.atua(6, olhos=[(1, 'meio'), (2, 'aberto')], boca=[(3, 'leve')], maoE=[(3, (12, -9), 'reta'), (6, (1, -5), 'reta')], prop=[(6, ('lente', 'E', -5, -11, 'fundo'))]); a.p['prop'] = None
    a.atua(4, maoE=[(4, SOLTA['T'][1])]); impulso(a)

def financeiro(a):
    # a cadeira passa por ele, salta para o caminhão, e a cabeça acompanha o arco
    M = a.marcas; M['salta'] = max(M['chega5'], len(a.q)) + 8; M['embarca'] = M['salta'] + 14; n = M['embarca'] + 6 - len(a.q); j = M['salta'] - len(a.q)
    a.atua(n, olhos=[(3, 'meio'), (4, 'fecha'), (6, 'meio'), (7, 'aberto')], incl=[(j - 6, 0), (j, 1), (j + 12, 1), (n, 0)], cab=[(j, (0, 0)), (j + 6, (-1, -1)), (j + 9, (-1, -1)), (j + 14, (-1, 1)), (n, (0, 0))], boca=[(j + 2, 'aberta'), (j + 15, 'leve')], corpo=[(j + 13, (0, 0)), (j + 15, (0, 1)), (n, (0, 0))])
    # libera o caminhão com dois acenos
    a.marca('sinal'); a.ergue_braco(6, 'D', incl=[(6, 1)], boca=[(2, 'fala'), (6, 'aberta')], cab=[(6, (0, -1))])
    a.acena(30, 'D', boca=[(6, 'fala'), (12, 'aberta'), (20, 'leve')], cab=[(20, (0, -1)), (26, (0, 0))]); a.baixa_braco(6, 'D', incl=[(7, 0)])
    a.vira('F'); a.p.update(boca='leve')
    # comemora: abaixa, pula com os braços para cima e aterrissa
    a.atua(6, corpo=[(5, (0, 3)), (6, (0, 3))], alt=[(4, -2)], maoD=[(5, (-11, -5))], maoE=[(5, (11, -5))], olhos=[(3, 'meio'), (4, 'feliz')], boca=[(3, 'sorriso')], cabelo=[(4, (0, 1))])
    a.p.update(mD='aberta', mE='aberta', boca='aberta')
    a.atua(3, corpo=[(3, (0, -1), 'reta')], alt=[(3, 1, 'reta')], maoD=[(3, (-14, -16), 'acelera')], maoE=[(3, (15, -16), 'acelera')], fD=[(3, 'ponta')], fE=[(3, 'ponta')], cabelo=[(2, (0, 0))]); a.marca('pula')
    a.atua(12, pulo=(0, 12, 9), alt=[(8, 1), (12, 0)], corpo=[(3, (0, 0)), (12, (0, 0))], maoD=[(2, (-15, -26), 'reta'), (6, (-15, -34), 'freia'), (9, (-15, -30)), (12, (-14, -20))], maoE=[(2, (16, -26), 'reta'), (6, (16, -34), 'freia'), (9, (16, -30)), (12, (15, -20))], cabelo=[(2, (0, 1)), (5, (0, 0)), (8, (0, -1)), (12, (0, -1))], cracha=[(3, (0, 0)), (6, (0, -1)), (11, (0, -1)), (12, (0, 0))])
    a.p.update(fD='chao', fE='chao', mD='punho'); a.atua(9, corpo=[(2, (0, 3), 'reta'), (5, (0, 2)), (9, (0, 0))], alt=[(2, -2, 'reta'), (6, -1), (9, 0)], maoD=[(4, (-11, -6)), (9, SOLTA['F'][0])], maoE=[(4, (13, -8)), (9, (12, -6))], cabelo=[(1, (0, 1)), (4, (0, 1)), (7, (0, 0))], boca=[(3, 'sorriso')])
    # e se despede de quem está vendo
    a.ergue_braco(6, incl=[(6, 1)]); a.marca('aceno'); a.acena(46); a.marca('fim')

def capa(a, n):
    """Na capa ele fica parado sobre a legenda, acena e apresenta o mapa."""
    a.p.update(olhos='feliz', boca='sorriso', incl=1); a.acena(38)
    a.baixa_braco(7, olhos=[(2, 'meio'), (3, 'aberto')], boca=[(4, 'leve')], incl=[(8, 0)]); a.vira('T', 3)
    a.atua(8, maoE=[(6, (19, -17), 'freia', 2), (8, (18, -16))], mE=[(2, 'aberta')], incl=[(6, 1)], boca=[(3, 'sorriso')])
    a.espera(n - len(a.q), pisca=12, maoE=[(14, (18, -17)), (26, (18, -16)), (36, (18, -17))], alt=[(8, 0), (12, -1), (22, -1), (26, 0), (30, 0), (34, -1)], incl=[(18, 1), (24, 2)])

def filme():
    a = Ator(*PARADAS[0]); sgc(a); a.marca('vai1'); a.anda(PARADAS[1]); a.marca('para2'); a.marcas['chega2'] = a.marcas['vai1'] + 1 + len(viagem(0)); portal(a); a.marca('vai2')
    a.anda((218, 92), (229, 103), (229, 211), (244, 226), PARADAS[2]); a.marca('para3'); focco(a); a.marca('vai3')
    a.anda((274, 238), PARADAS[3]); a.marca('para4'); sgq(a); a.marca('vai4'); a.marcas['chega5'] = a.marcas['anda4'] + 1 + len(viagem(3)); a.anda((426, 238), (442, 254), PARADAS[4]); a.marca('para5'); financeiro(a); return a.firma_bracos()
