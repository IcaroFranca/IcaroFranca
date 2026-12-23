"""As ferramentas por área, em caixas com as logomarcas oficiais. Sai em SVG, sem animação."""
import pathlib
from PIL import Image, ImageDraw
from iso import Iso, rgb, tom, CONTORNO
from base import *
from parque import COR

W, AQUI = 282, pathlib.Path(__file__).resolve().parent
FERRAMENTAS = [('FRONTEND', 'sgc', [('react', 'REACT'), ('typescript', 'TYPESCRIPT'), ('javascript', 'JAVASCRIPT'), ('vite', 'VITE'), ('html5', 'HTML5'), ('css3', 'CSS3')]), ('BACKEND', 'portal', [('node', 'NODE.JS'), ('express', 'EXPRESS'), ('java', 'JAVA'), ('rest', 'REST')]),
    ('DADOS', 'focco', [('supabase', 'SUPABASE'), ('postgresql', 'POSTGRESQL'), ('sqlite', 'SQLITE'), ('oracle', 'ORACLE')]), ('ENTREGA', 'fin', [('docker', 'DOCKER'), ('actions', 'ACTIONS'), ('git', 'GIT'), ('openid', 'SSO/OIDC'), ('tests', 'TESTES')])]
def grava():
    LIN = 61; H = LIN * 4 + 6; piso = rgb('#e9dfcb'); im = Image.new('RGBA', (W, H), piso); usos = []; d = ImageDraw.Draw(im)
    for l, (area, cor, itens) in enumerate(FERRAMENTAS):
        y0 = 4 + l * LIN; c = rgb(COR[cor]); d.rounded_rectangle((5, y0, W - 6, y0 + LIN - 4), 4, fill=tom(c, .9), outline=tom(c, -1.2)); d.rounded_rectangle((5, y0, 5 + larg(area) + 10, y0 + 11), 3, fill=tom(c, -.9)); texto(im, 11, y0 + 3, area, '#ffffff')
        for k, (ident, nome) in enumerate(itens):
            X = 27 + k * 45; I = Iso(im, X - 4, y0 + 32); I.sombra(20, 1, 5, 11, 0); I.caixa(0, 0, 0, 20, 12, 18, c, contorno=CONTORNO); I.parede_y(1, 12, 1, 18, 16, COR['creme']); miudo(im, X + 1, y0 + 50, nome, 'tinta_', True)
            x, y = I.p(2, 12, 15.5); usos.append(f'<use href="#{ident}" width="15" height="14" transform="matrix(1 .5 0 1 {x + .5} {y})"/>')
    simb = (AQUI / 'logomarcas.svg').read_text(encoding='utf-8').replace('#f3f1e9', '#2b2030'); cam, px = {}, im.load()
    for y in range(H):
        x = 0
        while x < W:
            a, c = x, px[x, y]
            while x < W and px[x, y] == c: x += 1
            if c != piso: cam.setdefault('#%02x%02x%02x' % c[:3], []).append(f'M{a} {y}h{x - a}v1h-{x - a}z')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * ZOOM}" height="{H * ZOOM}" role="img"><title>Ferramentas por área</title><defs>{simb}</defs><rect width="{W}" height="{H}" fill="#e9dfcb"/><g shape-rendering="crispEdges">' + ''.join(f'<path fill="{c}" d="{"".join(p)}"/>' for c, p in cam.items()) + f'</g><g color="#284f8e">{"".join(usos)}</g></svg>'
    (RAIZ / 'assets').mkdir(exist_ok=True); (RAIZ / 'assets' / 'ferramentas.svg').write_text(svg, encoding='utf-8', newline='\n'); print('ferramentas.svg', len(svg) // 1024, 'KB')
