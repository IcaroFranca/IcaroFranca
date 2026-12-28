"""O caminhão da entrega: bicudo, com capô, para-lamas e carroceria de ripas. Anda na direção y."""
import math
from PIL import Image
from iso import Iso, rgb, tom, CONTORNO

LATA, TETO, RIPA, PNEU, CROMO, VIDRO = (rgb(c) for c in ('#dc4638', '#fff0d2', '#c98d5c', '#3a374d', '#dfe2ec', '#a9dcee'))
RAIO, PISO = 6, 12                                                      # raio da roda e altura do assoalho da carroceria
EIXOS = (11, 55)
# altura da cabine, do capô e do para-lama ao longo do comprimento (a partir do quadro 41, uma medida por pixel)
CABINE = [29, 31, 32, 32, 32, 32, 32, 32, 31, 29, 26, 23, 20]
CAPO = [20, 20, 20, 20, 19, 19, 19, 18, 17, 15]
PARALAMA = [11, 14, 16, 17, 18, 18, 18, 18, 18, 18, 17, 17, 16, 15, 14]

def camada(I, pinta):
    """Desenha uma parte numa folha à parte e passa o contorno só na silhueta dela."""
    m = Image.new('RGBA', I.im.size); pinta(Iso(m, I.ox, I.oy)); cx = m.getbbox()
    if not cx: return
    a, b, c, d = cx; px = m.load(); W, H = m.size; vazio = lambda x, y: 0 <= x < W and 0 <= y < H and not px[x, y][3]
    borda = [(x, y) for y in range(b, d) for x in range(a, c) if px[x, y][3] and (vazio(x - 1, y) or vazio(x + 1, y) or vazio(x, y - 1) or vazio(x, y + 1))]
    for p in borda: px[p] = CONTORNO
    I.im.paste(m, (0, 0), m)
def disco(I, x, y, z, r, cor):
    """Círculo de pé, de frente para a direita."""
    for k in range(-r, r + 1): h = round(math.sqrt((r + .4) ** 2 - k * k)); I.parede_x(x, y + k, z - h, 1, 2 * h + 1, cor)
def roda(I, x, y, larg, giro):
    """Pneu com calota; giro em radianos: os quatro furos rodam com o chão."""
    z = 1 + RAIO
    for k in range(larg): disco(I, x + k, y, z, RAIO, tom(PNEU, .5) if k % 3 == 1 else PNEU)
    disco(I, x + larg, y, z, RAIO, tom(PNEU, -.7)); disco(I, x + larg, y, z, 4, tom(PNEU, .3)); disco(I, x + larg, y, z, 3, tom(CROMO, -.7)); disco(I, x + larg, y, z, 1, CROMO)
    for k in range(4): a = giro + k * math.pi / 2; I.parede_x(x + larg, y + round(2.4 * math.cos(a)), z + round(2.4 * math.sin(a)), 1, 1, PNEU)
def fatias(I, x, y, z, w, alturas, cor, lado, vidro=()):
    """Volume de perfil curvo: uma fatia por pixel de comprimento, de trás para a frente."""
    for k, h in enumerate(alturas):
        c = VIDRO if k in vidro else cor(k) if callable(cor) else cor; I.caixa(x, y + k, z, w, 1, h - z, c, contorno=False); I.parede_x(x + w, y + k, z, 1, h - z, lado)
        if k in vidro: I.parede_y(x, y + k + 1, z, w, h - z, VIDRO); I._losango(x, y + k, h, w, 1, VIDRO)
def farol(I, x, y, z, aceso):
    """Farol redondo, de frente, com aro."""
    for r, cor in ((3, tom(CROMO, -2.6)), (2, CROMO), (1, rgb('#fff7c4' if aceso else '#f7b93e'))):
        for k in range(-r, r + 1): h = round(math.sqrt((r + .3) ** 2 - k * k)); I.parede_y(x + 3 + k, y, z + 3 - h, 1, 2 * h + 1, cor)
    aceso and I.parede_y(x + 3, y, z + 3, 1, 2, '#ffffff')

def caminhao(I, y, dz=0, carga=None, giro=0., aceso=False):
    """y: onde a traseira está. dz: a suspensão (as rodas ficam no chão). carga: desenha o que vai dentro da carroceria."""
    x = 452; I.sombra(x + 3, y + 3, 34, 59, 1); escuro, lado = tom(LATA, -2.2), tom(LATA, -1.1); z = PISO + dz; ripa, fundo = tom(RIPA, -.9), tom(RIPA, .3)
    def rodas(J, a): [roda(J, a, y + e, 5, giro) for e in EIXOS]
    camada(I, lambda J: rodas(J, x + 1))
    # ---- carroceria: chassi, assoalho e as duas grades de trás
    def tras(J):
        J.caixa(x + 6, y + 1, 6 + dz, 20, 62, 4, '#4a4760', contorno=False); J.caixa(x, y, z - 2, 32, 40, 2, tom(RIPA, -.5), contorno=False); [J.linha_y(y + 1, y + 40, x + a, z, tom(RIPA, -.2)) for a in range(6, 32, 5)]
        J.caixa(x, y, z, 2, 40, 11, RIPA, contorno=False); J.caixa(x + 2, y, z, 30, 2, 11, RIPA, contorno=False)
        for q in (3, 7): J.parede_x(x + 2, y + 2, z + q, 38, 1, tom(RIPA, -2)); J.parede_y(x + 2, y + 2, z + q, 28, 1, tom(RIPA, -1.6))
        for b in (12, 25): J.parede_x(x + 2, y + b, z, 2, 11, tom(RIPA, -1.9))
    camada(I, lambda J: rodas(J, x + 26)); camada(I, tras); [I.anota('caixa', *v) for v in ((x, y, z - 2, 32, 40, 2), (x, y, z, 2, 40, 11), (x + 2, y, z, 30, 2, 11))]
    carga and carga()
    # ---- grades da frente e da direita: três ripas e os montantes
    def grades(J):
        J.caixa(x, y + 38, z - 2, 32, 2, 13, RIPA, contorno=False); J.caixa(x + 30, y + 2, z, 2, 38, 11, RIPA, contorno=False); J.parede_x(x + 32, y, z - 2, 40, 13, ripa)
        for q in (3, 7): J.parede_x(x + 32, y, z + q, 40, 1, tom(RIPA, -2.4)); J.parede_x(x + 32, y, z + q - 1, 40, 1, tom(RIPA, -.3))
        J.parede_x(x + 32, y, z - 2, 40, 2, tom(LATA, -.6))
        for b in (1, 13, 25, 37): J.parede_x(x + 32, y + b, z - 1, 2, 12, '#6b4a5e')
        J.parede_x(x + 32, y, z - 2, 2, 2, '#ffb3a6')
    camada(I, grades); I.anota('caixa', x + 2, y + 38, z, 30, 2, 11); I.anota('caixa', x + 30, y + 2, z, 2, 38, 11)
    # ---- cabine: teto creme, para-brisa inclinado, porta
    c = y + 41; b0 = 7 + dz; alt = lambda v: [h + dz for h in v]
    def cabine(J):
        fatias(J, x + 3, c, b0, 26, alt(CABINE), lambda k: TETO if k < 9 else LATA, lado, vidro=(9, 10, 11, 12))
        J.parede_x(x + 29, c, 27 + dz, 9, 2, tom(TETO, -.9)); [J.parede_x(x + 29, c + k, 28 + dz, 1, CABINE[k] - 28, tom(TETO, -.9)) for k in range(9)]
        for k, h in enumerate((7, 7, 7, 7, 7, 7, 5, 2)): J.parede_x(x + 29, c + 3 + k, 20 + dz, 1, h, tom(VIDRO, -.8)); h == 7 and k in (1, 2) and J.parede_x(x + 29, c + 3 + k, 21 + dz + k, 1, 3, tom(VIDRO, .6))
        J.parede_x(x + 29, c, 17 + dz, 13, 1, TETO); J.parede_x(x + 29, c + 1, b0 + 1, 1, 19, escuro); J.parede_x(x + 29, c + 3, 14 + dz, 3, 1, CROMO)
        for k in range(9, 13):      # colunas e o reflexo do para-brisa
            h = CABINE[k] + dz; q = CABINE[k - 1] - CABINE[k]
            for a, w, cor in ((3, 2, LATA), (15, 1, LATA), (27, 2, LATA), (22 - (k - 9) * 2, 3, tom(VIDRO, 1)), (9 - (k - 9), 1, tom(VIDRO, 1))): J.parede_y(x + a, c + k, h, w, q, cor); J._losango(x + a, c + k, h, w, 1, cor)
    camada(I, cabine); I.anota('caixa', x + 3, c, b0, 26, 13, 13)
    # ---- frente: para-lamas, capô, grade, faróis e para-choque
    f, t = c + 13, c + 23; lata = tom(LATA, -.2)
    def paralama(J, a, w):
        for k, h in enumerate(PARALAMA):      # recortado em volta da roda
            d = abs(y + 48 + k - y - EIXOS[1]); z0 = max(b0 + 1, 1 + RAIO + round(math.sqrt(max(0, (RAIO + 1.6) ** 2 - d * d)))) if d < RAIO + 1.6 else b0 + 1
            fatias(J, x + a, y + 48 + k, min(z0, h + dz - 2), w, [h + dz], lata, lado)
    def frente(J):
        paralama(J, 1, 8); fatias(J, x + 8, f, b0, 16, alt(CAPO), LATA, lado); J.linha_y(f, f + 8, x + 16, 20 + dz, TETO); J.linha_y(f + 1, f + 7, x + 23, 19 + dz, escuro)
        J.parede_y(x + 9, t, b0 + 1, 14, 8, CROMO); [J.parede_y(x + 10 + k * 2, t, b0 + 2, 1, 6, '#4a4760') for k in range(6)]
        paralama(J, 23, 8); [farol(J, x + a, t - 1, 9 + dz, aceso) for a in (1, 24)]
    def choque(J): J.caixa(x + 2, t + 1, 5 + dz, 29, 2, 3, tom(CROMO, -.5), contorno=False); J.parede_y(x + 12, t + 3, 4 + dz, 9, 4, '#f7b93e'); J.parede_y(x + 14, t + 3, 5 + dz, 5, 1, '#6b4a5e')
    camada(I, lambda J: roda(J, x + 25, y + EIXOS[1], 5, giro)); camada(I, frente); camada(I, choque); I.anota('caixa', x + 2, f, b0, 28, 13, 9)
    camada(I, lambda J: J.caixa(x + 29, c + 11, 20 + dz, 3, 1, 4, CROMO, contorno=False))      # retrovisor
