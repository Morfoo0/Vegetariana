# Arte de la escena 1.2 (la nevera). Misma tecnica que el demo web:
# se dibuja plano, se ilumina pixel a pixel y se reduce a la paleta con tramado Bayer 4x4.
# Uso:  python arte_1_2.py      -> escribe PNG en arte/1_2/
# R, P, E, finish, lamp, pack, standing y kitchen son las funciones del demo, pasadas tal cual.
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
SALIDA = os.path.join(AQUI, '1_2')
FUENTE = os.path.join(AQUI, '..', 'agsfnt0.ttf')
W, H = 320, 180

PAL = np.array([[int(h[i:i + 2], 16) for i in (0, 2, 4)] for h in (
    '08060a 120d16 1d1520 2b2029 0b1418 122229 1c343a 2b4d50 44706c 6b9890 9dc0b0 cfe3d2 f2f5e6 101a2c '
    '1c2d48 31496a 587596 2a0a0e 4a1016 74191d a62a28 d04a3c ea8a6c 2c1a14 482c1e 6b452c 94673f bd9058 '
    'dcbc84 f1e2b8 5b3a35 8a5a4c b88068 dcaa8a f0cfb0 243018 445428 74883c a9bf5a 4c4650 76707a a8a3a6').split()])
BAYER = np.array([0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5])


class Lienzo:
    def __init__(s, w=W, h=H):
        s.w, s.h = w, h
        s.a = np.zeros((h, w, 3), np.uint8)
        s.m = np.zeros((h, w), bool)   # lo dibujado mientras rec=True: asi se recorta un sprite
        s.rec = False


g = None
jr = lambda v: math.floor(v + .5)      # Math.round de JavaScript


def hexc(c):
    c = c.lstrip('#')
    return [int(c[i:i + 2], 16) for i in (0, 2, 4)]


def _fill(x, y, w, h, c):
    x0, y0, x1, y1 = max(0, x), max(0, y), min(g.w, x + w), min(g.h, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    g.a[y0:y1, x0:x1] = hexc(c)
    if g.rec:
        g.m[y0:y1, x0:x1] = True


def R(x, y, w, h, c):
    _fill(int(x), int(y), int(w), int(h), c)


def P(pts, c):
    ys = [p[1] for p in pts]
    b, n, y = max(ys), len(pts), math.floor(min(ys))
    while y < b:
        m, xs = y + .5, []
        for i, p in enumerate(pts):
            q = pts[(i + 1) % n]
            if (p[1] <= m) != (q[1] <= m):
                xs.append(p[0] + (m - p[1]) * (q[0] - p[0]) / (q[1] - p[1]))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            l = jr(xs[i])
            _fill(l, y, max(1, jr(xs[i + 1]) - l), 1, c)
        y += 1


def E(cx, cy, rx, ry, c):
    ry = int(ry)
    for y in range(-ry, ry + 1):
        w = jr(rx * math.sqrt(max(0, 1 - (y / (ry + .4)) ** 2)))
        _fill(jr(cx - w), jr(cy + y), w * 2 + 1, 1, c)


def linea(pts, c):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            R(jr(x0 + (x1 - x0) * i / n), jr(y0 + (y1 - y0) * i / n), 1, 1, c)


def lamp(x, y, cx, cy, r):
    d = np.hypot(x - cx, (y - cy) * 1.15) / r
    return 1 / (1 + d * d * 2.4)


def finish(L, sp=26):
    Y, X = np.mgrid[0:g.h, 0:g.w]
    l = np.stack([np.broadcast_to(np.asarray(v, float), X.shape) for v in L(X.astype(float), Y.astype(float))], -1)
    b = (BAYER[(Y & 3) * 4 + (X & 3)] / 16 - .47) * sp
    c = np.clip(g.a * l + b[..., None], 0, 255).astype(int) & 252
    d = ((c[:, :, None, :] - PAL[None, None]) ** 2 * np.array([.9, 1.3, .8])).sum(-1)
    g.a = PAL[d.argmin(-1)].astype(np.uint8)


# ===================== figuras y objetos =====================

# Ella: siempre de espaldas. giro 0..5: la cabeza gira hacia la derecha; solo asoma una franja
# de piel sin rasgos, y el pelo la tapa. La cara no existe en ningun fotograma.
def standing(x, y, b=0, giro=0):
    n, nd, s = '#e4e2d6', '#a9b1ac', '#e0b090'
    P([[x - 7, y + 64], [x - 2, y + 64], [x - 2, y + 84], [x - 6, y + 84]], s)
    P([[x + 3, y + 64], [x + 8, y + 64], [x + 7, y + 84], [x + 3, y + 84]], s)
    R(x - 9, y + 83, 7, 3, s); R(x + 3, y + 83, 8, 3, s)
    P([[x - 10, y + 19 + b], [x + 10, y + 19 + b], [x + 13, y + 40], [x + 17, y + 69], [x - 16, y + 69], [x - 12, y + 40]], n)
    P([[x - 10, y + 19 + b], [x - 3, y + 19 + b], [x - 5, y + 45], [x - 7, y + 69], [x - 16, y + 69], [x - 12, y + 40]], nd)
    P([[x + 3, y + 40], [x + 5, y + 40], [x + 8, y + 69], [x + 4, y + 69]], nd)
    P([[x - 11, y + 20 + b], [x - 8, y + 22 + b], [x - 12, y + 42], [x - 11, y + 56], [x - 15, y + 56], [x - 16, y + 40]], '#b98a72')
    P([[x + 10, y + 20 + b], [x + 13, y + 24 + b], [x + 17, y + 41], [x + 15, y + 57], [x + 12, y + 56], [x + 13, y + 42]], s)
    hx = x + (0, 1, 2, 3, 3, 4)[giro]
    w = (0, 3, 6, 9, 11, 14)[giro]          # cuanta piel asoma; con 14 la cabeza ha dado mas vuelta de la posible
    E(hx, y + 9 + b, 7, 9, '#17121a')
    P([[hx - 8, y + 8 + b], [hx + 7, y + 8 + b], [x + 9, y + 24 + b], [x + 6, y + 40 + b], [x - 3, y + 43 + b], [x - 9, y + 36 + b], [x - 10, y + 22 + b]], '#17121a')
    for i in range(5):
        P([[hx - 5 + i * 3, y + 4 + b], [hx - 4 + i * 3, y + 4 + b], [x - 5 + i * 3.2, y + 36 + b], [x - 6 + i * 3.2, y + 36 + b]],
          '#5b5666' if i > 2 else '#2e2734')
    if w:
        l = hx + 8 - w                      # piel lisa, sin un solo rasgo
        P([[l + 1, y + 3 + b], [hx + 6, y + 3 + b], [hx + 8, y + 7 + b], [hx + 8, y + 13 + b], [hx + 5, y + 18 + b], [l + 2, y + 18 + b], [l, y + 13 + b], [l, y + 7 + b]], s)
        if w >= 6:
            R(hx + 1, y + 18 + b, 4, 3, s)      # el cuello, del mismo tono que el ovalo
        # flequillo: un arco que baja por las dos sienes, no una visera recta
        P([[hx - 8, y + 7 + b], [hx - 7, y + 3 + b], [hx - 4, y + b], [hx + 4, y + b], [hx + 7, y + 3 + b], [hx + 8, y + 7 + b], [hx + 8, y + 10 + b],
           [hx + 7, y + 7 + b], [hx + 5, y + 5 + b], [hx + 2, y + 4 + b], [l + 3, y + 4 + b], [l + 1, y + 6 + b], [l, y + 9 + b], [l - 1, y + 6 + b]], '#17121a')
        for j in range((w + 2) // 5):       # el pelo cruza la piel
            sx = l + 2 + j * 5
            P([[sx, y + 3 + b], [sx + 1, y + 3 + b], [sx + 1 + (j % 2), y + 20 + b + j % 3], [sx + (j % 2), y + 20 + b + j % 3]], '#17121a')


# Propuesta (no esta en el demo): el marido de espaldas, en pijama.
PJ, PJD, PJO, SK, SKD, PELO = '#587596', '#31496a', '#1c2d48', '#dcaa8a', '#b88068', '#120d16'


# La cabeza vista por detras: el pelo baja hasta la nuca y se estrecha hacia el cuello.
def cabeza_espaldas(x, y):
    P([[x - 7, y + 9], [x - 7, y + 3], [x - 4, y], [x + 4, y], [x + 7, y + 3], [x + 7, y + 9], [x + 6, y + 12], [x + 4, y + 15], [x + 2, y + 17],
       [x - 2, y + 17], [x - 4, y + 15], [x - 6, y + 12]], PELO)
    linea([[x - 3, y + 1], [x - 2, y + 5]], '#76707a')                  # la raya
    R(x - 8, y + 7, 2, 4, SKD); R(x + 7, y + 7, 2, 4, SK)
    R(x - 8, y + 6, 2, 1, '#08060a'); R(x + 7, y + 6, 2, 1, '#08060a')  # patillas de las gafas


# 2. Sentado a la mesa, de espaldas, en el borde de abajo de la escena. y = coronilla; el asiento queda en y + 59.
def hombre_sentado(x, y):
    SI, SID = '#6b452c', '#4a2c1e'
    P([[x - 5, y + 19], [x + 5, y + 19], [x + 12, y + 26], [x + 12, y + 40], [x + 11, y + 59], [x - 11, y + 59], [x - 12, y + 40], [x - 12, y + 26]], PJ)
    P([[x - 5, y + 19], [x - 1, y + 19], [x - 2, y + 59], [x - 11, y + 59], [x - 12, y + 40], [x - 12, y + 26]], PJD)
    for i in (-8, -4, 0, 4, 8):
        R(x + i, y + 27, 1, 31, PJO if i < 0 else PJD)
    P([[x - 13, y + 27], [x - 9, y + 23], [x - 12, y + 45], [x - 17, y + 45]], PJD)     # los brazos, doblados hacia la mesa
    P([[x + 9, y + 23], [x + 13, y + 27], [x + 17, y + 45], [x + 12, y + 45]], PJ)
    R(x - 5, y + 18, 11, 2, '#cfe3d2')
    R(x - 3, y + 14, 7, 5, SK); R(x - 3, y + 14, 3, 5, SKD)
    E(x, y + 8, 7, 8, SK)
    cabeza_espaldas(x, y)
    # la silla: el respaldo queda delante de su espalda
    R(x - 14, y + 58, 29, 4, SI); R(x - 14, y + 61, 29, 1, SID)
    R(x - 14, y + 30, 3, 50, SI); R(x + 12, y + 30, 3, 50, SI); R(x - 14, y + 30, 1, 50, SID)
    R(x - 14, y + 30, 29, 4, SI); R(x - 14, y + 33, 29, 1, SID); R(x - 11, y + 45, 23, 3, SI)


# El marido, como en su retrato: pelo corto con raya a un lado, gafas, hombros caidos. En pijama.
# f: 0 y 2 quieto o de paso, 1 y 3 con un pie en el aire.
def hombre_espaldas(x, y, f=0):
    izq, der = {1: (3, 0), 3: (0, 3)}.get(f, (0, 0))
    da = {1: 1, 3: -1}.get(f, 0)
    x += da
    P([[x - 9, y + 56], [x - 1, y + 56], [x - 1, y + 91 - izq], [x - 8, y + 91 - izq]], PJD); R(x - 10, y + 90 - izq, 9, 3, '#4c4650')
    P([[x + 1, y + 56], [x + 9, y + 56], [x + 8, y + 91 - der], [x + 1, y + 91 - der]], PJ); R(x + 1, y + 90 - der, 9, 3, '#76707a')
    P([[x - 5, y + 19], [x + 5, y + 19], [x + 12, y + 26], [x + 12, y + 40], [x + 11, y + 59], [x - 11, y + 59], [x - 12, y + 40], [x - 12, y + 26]], PJ)
    P([[x - 5, y + 19], [x - 1, y + 19], [x - 2, y + 59], [x - 11, y + 59], [x - 12, y + 40], [x - 12, y + 26]], PJD)
    for i in (-8, -4, 0, 4, 8):
        R(x + i, y + 27, 1, 31, PJO if i < 0 else PJD)
    P([[x - 13, y + 27], [x - 9, y + 23], [x - 11, y + 57 + da], [x - 16, y + 57 + da]], PJD); R(x - 16, y + 57 + da, 5, 4, SKD)
    P([[x + 9, y + 23], [x + 13, y + 27], [x + 16, y + 57 - da], [x + 11, y + 57 - da]], PJ); R(x + 11, y + 57 - da, 5, 4, SK)
    R(x - 5, y + 18, 11, 2, '#cfe3d2')                                  # cuello del pijama
    R(x - 3, y + 14, 7, 5, SK); R(x - 3, y + 14, 3, 5, SKD)
    E(x, y + 8, 7, 8, SK)
    cabeza_espaldas(x, y)


def _pierna(hx, hy, ang, largo, sube, ancho, c, pie, cpie):
    fx, fy = hx + math.sin(ang) * largo, hy + math.cos(ang) * largo - sube
    kx, ky = (hx + fx) / 2 + (2 if sube > 1 else 0), (hy + fy) / 2
    a = ancho / 2
    P([[hx - a, hy], [hx + a, hy], [kx + a, ky], [kx - a + 1, ky]], c)
    P([[kx - a + 1, ky], [kx + a, ky], [fx + a - 1, fy], [fx - a + 1, fy]], c)
    R(jr(fx - a + 1), jr(fy - 1), pie, 3, cpie)


def _brazo(sx, sy, ang, largo, ancho, c, cmano):
    hx, hy = sx + math.sin(ang) * largo, sy + math.cos(ang) * largo
    a = ancho / 2
    P([[sx - a, sy], [sx + a, sy], [hx + a, hy], [hx - a, hy]], c)
    R(jr(hx - a), jr(hy), ancho, 4, cmano)


# De perfil, mirando a la derecha (AGS lo voltea para la izquierda). i: 0..5 andando, None quieto.
def hombre_perfil(x, y, i=None):
    t = 0 if i is None else 2 * math.pi * i / 6
    ang = 0 if i is None else .42 * math.sin(t)
    c = 0 if i is None else math.cos(t)
    y += 1 if i is not None and abs(math.sin(t)) < .5 else 0
    _pierna(x, y + 57, -ang, 34, max(0, -c) * 3, 9, PJO, 10, '#4c4650')
    _brazo(x, y + 25, ang * .8, 30, 5, PJO, SKD)
    P([[x - 5, y + 21], [x + 2, y + 20], [x + 6, y + 28], [x + 6, y + 58], [x - 6, y + 58], [x - 7, y + 36], [x - 7, y + 27]], PJ)
    P([[x - 5, y + 21], [x - 2, y + 21], [x - 3, y + 58], [x - 6, y + 58], [x - 7, y + 36], [x - 7, y + 27]], PJD)
    R(x + 1, y + 28, 1, 30, PJD); R(x + 4, y + 30, 1, 28, PJD)
    R(x - 1, y + 19, 7, 2, '#cfe3d2')
    _pierna(x, y + 57, ang, 34, max(0, c) * 3, 9, PJ, 10, '#76707a')
    _brazo(x - 1, y + 25, -ang * .8, 30, 5, PJD, SK)
    R(x, y + 15, 5, 5, SK); R(x, y + 15, 2, 5, SKD)
    E(x + 3, y + 8, 6, 8, SK)
    P([[x - 4, y + 11], [x - 4, y + 4], [x - 1, y], [x + 6, y], [x + 9, y + 3], [x + 6, y + 3], [x + 4, y + 5], [x + 3, y + 9], [x, y + 13], [x - 3, y + 13]], PELO)
    linea([[x + 4, y + 1], [x + 7, y + 3]], '#76707a')
    R(x + 1, y + 8, 2, 3, SKD)
    R(x + 9, y + 9, 2, 2, SK)                                           # nariz
    R(x + 3, y + 7, 5, 1, '#08060a'); R(x + 7, y + 6, 3, 4, '#08060a'); R(x + 8, y + 7, 1, 2, '#9dc0b0')   # patilla y cristal
    R(x + 7, y + 13, 2, 1, '#5b3a35')


# Ella de perfil: el pelo le tapa la cara entera, siempre. llevada=True: la llevan de la mano.
def ella_perfil(x, y, i=None, llevada=False):
    n, nd, s, sd = '#e4e2d6', '#a9b1ac', '#e0b090', '#b98a72'
    t = 0 if i is None else 2 * math.pi * i / 6
    ang = 0 if i is None else .32 * math.sin(t)
    c = 0 if i is None else math.cos(t)
    y += 1 if i is not None and abs(math.sin(t)) < .5 else 0
    quieta = llevada and i is None
    if quieta:
        _pierna(x - 1, y + 60, -.3, 25, 0, 5, sd, 7, sd); _pierna(x, y + 60, -.08, 25, 0, 5, s, 7, s)
    else:
        _pierna(x, y + 60, -ang, 25, max(0, -c) * 2, 5, sd, 7, sd)
    P([[x - 5, y + 20], [x + 4, y + 20], [x + 7, y + 40], [x + 10, y + 68], [x - 11, y + 68], [x - 8, y + 40]], n)
    P([[x - 5, y + 20], [x - 1, y + 20], [x - 3, y + 44], [x - 4, y + 68], [x - 11, y + 68], [x - 8, y + 40]], nd)
    if not quieta:
        _pierna(x, y + 60, ang, 25, max(0, c) * 2, 5, s, 7, s)
        P([[x - 6, y + 60], [x + 6, y + 60], [x + 10, y + 68], [x - 11, y + 68]], n); P([[x - 6, y + 60], [x - 2, y + 60], [x - 4, y + 68], [x - 11, y + 68]], nd)
    if not llevada:
        _brazo(x, y + 23, -ang * .7, 28, 4, s, s)
    else:
        P([[x, y + 22], [x + 3, y + 24], [x + 22, y + 35], [x + 21, y + 39], [x, y + 28]], s); R(x + 21, y + 35, 4, 4, s)
    k = 0 if i is None else (1 if c > .3 else -1 if c < -.3 else 0)       # el pelo se mece
    E(x + 1, y + 9, 7, 9, '#17121a')
    P([[x - 7, y + 6], [x + 8, y + 5], [x + 9, y + 20], [x + 7, y + 34 + k], [x + 4, y + 24], [x + 2, y + 42], [x - 6, y + 43 - k], [x - 10, y + 32], [x - 9, y + 14]], '#17121a')
    for j, col in enumerate(('#2e2734', '#2e2734', '#5b5666', '#2e2734', '#5b5666')):
        P([[x - 5 + j * 3, y + 3], [x - 4 + j * 3, y + 3], [x - 6 + j * 3.4, y + 30 + (j % 2) * 6], [x - 7 + j * 3.4, y + 30 + (j % 2) * 6]], col)


def pack(x, y):
    P([[x + 2, y], [x + 17, y], [x + 20, y + 8], [x, y + 8]], '#efe8da')
    P([[x + 4, y + 1], [x + 15, y + 1], [x + 17, y + 6], [x + 3, y + 6]], '#c03a34')
    P([[x + 7, y + 2], [x + 13, y + 2], [x + 12, y + 4], [x + 6, y + 4]], '#eba48c')


def ventana(x, y, dia):     # en el demo esta en 28,16
    R(x, y, 58, 58, '#c8b896')
    R(x + 3, y + 3, 52, 52, '#dfeaf0' if dia else '#1a2b48')
    if not dia:
        P([[x + 3, y + 40], [x + 14, y + 34], [x + 22, y + 38], [x + 32, y + 29], [x + 44, y + 36], [x + 55, y + 32], [x + 55, y + 55], [x + 3, y + 55]], '#0d1526')
        for a, b in ((10, 44), (24, 46), (36, 40), (42, 44), (49, 40)):
            R(x + a, y + b, 2, 2, '#e6c070')
    else:
        P([[x + 3, y + 36], [x + 17, y + 31], [x + 32, y + 37], [x + 55, y + 30], [x + 55, y + 55], [x + 3, y + 55]], '#a9b8bf')
        R(x + 12, y + 24, 9, 31, '#93a4ac'); R(x + 34, y + 18, 12, 37, '#9dadb4')
    R(x + 28, y + 3, 2, 52, '#c8b896'); R(x + 3, y + 28, 52, 2, '#c8b896'); R(x - 3, y + 57, 64, 4, '#e0d2b0')


def reloj(hora):            # aguja corta: (5,3) son las cuatro, (-5,3) las ocho. La larga, a las doce.
    E(112, 30, 10, 10, '#3d2a22'); E(112, 30, 8, 8, '#efe6cc')
    for i in range(7):
        R(112, 30 - i, 1, 1, '#1a1216')
    for i in range(6):
        R(112 + hora[0] * i / 6, 30 + hora[1] * i / 6, 2, 1, '#1a1216')


def suelo_madera():
    R(0, 132, W, 48, '#8a5f42')
    for i in range(14):
        P([[160 + (i - 7) * 26, 132], [161 + (i - 7) * 26, 132], [161 + (i - 7) * 58, 180], [158 + (i - 7) * 58, 180]], '#5a3a28')
    for y in (139, 150, 165):
        R(0, y, W, 1, '#5a3a28')
    R(0, 129, W, 3, '#4a3428')


# nevera: 0 cerrada, 1 abierta (primera vez), 2 con mas carne (segunda vez), 3 = 2 con la puerta mas abierta
def kitchen(dia=False, nevera=1, hora=None, colgado='abrigo', vaso=False):
    R(0, 0, W, 132, '#6f9c96')
    for y in range(52, 98, 8):
        for x in range(0, 180, 10):
            R(x, y, 9, 7, '#86b3aa'); R(x, y, 9, 1, '#a5cbbf')
    R(0, 0, W, 6, '#34504e')
    suelo_madera()
    ventana(28, 16, dia)
    reloj(hora or ((-5, 3) if dia else (5, 3)))
    # encimera
    R(10, 98, 124, 6, '#d9cdb4'); R(10, 103, 124, 2, '#7e705c'); R(13, 105, 118, 36, '#8f7a5c')
    for x in (13, 53, 93):
        R(x + 2, 108, 35, 30, '#a89070'); R(x + 2, 108, 35, 1, '#cbb48e'); R(x + 16, 112, 8, 2, '#4a3c30')
    R(13, 139, 118, 4, '#3c2c24')
    R(36, 95, 34, 4, '#9fb0b2'); P([[50, 95], [50, 82], [60, 82], [60, 87], [58, 87], [58, 85], [53, 85], [53, 95]], '#c6d2d2')
    R(118, 86, 9, 12, '#6a4a3a'); R(116, 88, 13, 2, '#8a6248')
    for a, b, c in ((118, 72, '#c9a878'), (121, 70, '#a57e56'), (125, 74, '#dcc090')):
        R(a, b, 2, 14, c)
    if vaso:
        R(76, 89, 7, 9, '#cfe3e6'); R(77, 92, 5, 5, '#8fb6c2')
    # nevera
    fx, fy = 182, 36
    R(fx - 2, fy - 2, 52, 110, '#5f6b6b'); R(fx, fy, 48, 106, '#dfe5dc')
    if nevera:
        R(fx + 3, fy + 30, 42, 72, '#f6faee')
        for y in (52, 68, 84):
            R(fx + 3, fy + y, 42, 2, '#a9c0bc')
        if nevera == 1:
            pack(fx + 6, fy + 43); pack(fx + 24, fy + 43); pack(fx + 8, fy + 59)
            R(fx + 31, fy + 54, 5, 14, '#eef0f0'); R(fx + 31, fy + 58, 5, 4, '#4a88a0'); R(fx + 38, fy + 57, 5, 11, '#b4552f')
            pack(fx + 5, fy + 75); pack(fx + 24, fy + 75)
            R(fx + 7, fy + 90, 33, 11, '#c9d9c8'); R(fx + 10, fy + 92, 8, 6, '#7f9a4c'); R(fx + 24, fy + 93, 9, 5, '#c8743c')
        else:       # todo es carne: dos alturas por balda, tambien en el cajon y en la puerta
            for y, xs in ((34, (5, 24)), (43, (4, 23)), (59, (3, 14, 24)), (75, (4, 24)), (71, (13,))):
                for x in xs:
                    pack(fx + x, fy + y)
            R(fx + 5, fy + 88, 38, 14, '#c9d9c8'); R(fx + 7, fy + 90, 34, 12, '#a62a28')
            for a, b in ((8, 91), (17, 95), (27, 92), (34, 96)):
                R(fx + a, fy + b, 6, 3, '#d04a3c'); R(fx + a + 1, fy + b, 3, 1, '#eba48c')
            R(fx + 18, fy + 102, 2, 3, '#74191d'); R(fx + 31, fy + 102, 1, 2, '#74191d')
        a = 36 if nevera == 3 else 22          # cuanto se abre la puerta
        k = a / 22
        P([[fx + 48, fy + 29], [fx + 48 + a, fy + 25 - (k - 1) * 8], [fx + 48 + a, fy + 112 + (k - 1) * 12], [fx + 48, fy + 103]], '#e9eee4')
        P([[fx + 51, fy + 34], [fx + 45 + a, fy + 31 - (k - 1) * 8], [fx + 45 + a, fy + 105 + (k - 1) * 11], [fx + 51, fy + 99]], '#c4d1cb')
        for y in (52, 76, 96):
            P([[fx + 51, fy + y], [fx + 45 + a, fy + y + (k - 1) * 3], [fx + 45 + a, fy + y + 4 + (k - 1) * 3], [fx + 51, fy + y + 3]], '#eef4ea')
        if nevera == 1:
            R(fx + 55, fy + 42, 4, 10, '#e8c86a'); R(fx + 61, fy + 41, 4, 11, '#d8d8d0')
        else:
            for x, y in ((53, 44), (53, 68), (53, 88)):
                P([[fx + x, fy + y], [fx + x + 12 * k, fy + y], [fx + x + 13 * k, fy + y + 8], [fx + x, fy + y + 8]], '#efe8da')
                P([[fx + x + 2, fy + y + 1], [fx + x + 10 * k, fy + y + 1], [fx + x + 11 * k, fy + y + 6], [fx + x + 2, fy + y + 6]], '#c03a34')
    else:
        R(fx, fy + 28, 48, 2, '#7d8a88'); R(fx + 4, fy + 36, 3, 22, '#7d8a88'); R(fx + 4, fy + 10, 3, 12, '#7d8a88')
    R(fx + 30, fy + 8, 9, 7, '#e8d89a'); R(fx + 32, fy + 10, 5, 1, '#8a6a4a')
    # puerta del pasillo y perchero
    R(281, 34, 39, 108, '#5a4032'); R(285, 38, 35, 104, '#a8937c' if dia else '#1c1620')
    if dia:
        P([[290, 44], [315, 44], [315, 86], [290, 86]], '#8d775f'); P([[290, 94], [315, 94], [315, 136], [290, 136]], '#8d775f'); R(288, 90, 4, 5, '#e3c98a')
    R(273, 82, 6, 9, '#e6ddc6'); R(275, 85, 2, 3, '#8f8676')
    if colgado == 'abrigo' and nevera != 3:
        R(255, 40, 14, 3, '#4a3428')
        P([[259, 43], [266, 43], [272, 52], [273, 90], [269, 92], [268, 112], [256, 112], [255, 92], [251, 90], [252, 52]], '#8a4a40')
        P([[261, 44], [264, 44], [263, 112], [261, 112]], '#5a2c2a'); P([[266, 46], [271, 53], [272, 88], [269, 88]], '#b0685a')
    if colgado == 'camisa':     # planchada, en su percha: cuello, mangas y botones
        bl, sm = '#eef0ee', '#aab3be'
        R(255, 40, 14, 3, '#4a3428'); R(261, 41, 2, 3, '#76707a'); P([[254, 46], [262, 43], [270, 46], [270, 47], [254, 47]], '#6b452c')
        P([[252, 48], [256, 46], [255, 75], [249, 74]], bl); P([[268, 46], [272, 48], [275, 74], [269, 75]], bl)
        R(249, 74, 6, 2, sm); R(269, 74, 6, 2, sm)
        P([[257, 45], [267, 45], [271, 48], [270, 81], [254, 81], [253, 48]], bl)
        R(254, 50, 1, 24, sm); R(269, 50, 1, 24, sm); R(254, 81, 17, 1, sm)
        P([[257, 44], [262, 49], [260, 51], [256, 47]], '#ffffff'); P([[267, 44], [262, 49], [264, 51], [268, 47]], '#ffffff')
        linea([[257, 44], [262, 49], [267, 44]], sm)
        R(262, 50, 1, 31, sm)
        for yy in range(54, 80, 6):
            R(261, yy, 1, 1, '#4c4650')


def cuenco(x, y, arroz):        # x centro, y borde
    if arroz:
        E(x, y, 9, arroz, '#f6f3ea'); R(x - 4, y - arroz + 2, 2, 1, '#dcd4c0'); R(x + 2, y - 2, 2, 1, '#dcd4c0')
    P([[x - 10, y], [x + 11, y], [x + 7, y + 8], [x - 6, y + 8]], '#efe8d8')
    P([[x + 3, y + 1], [x + 11, y + 1], [x + 7, y + 8], [x + 2, y + 8]], '#b9b2a4')
    R(x - 10, y, 21, 1, '#4a88a0'); R(x - 5, y + 8, 11, 2, '#8a8478')


def hilo(x, y, tramo):          # nace dentro del cuenco, cruza la mesa y cuelga del borde. tramo 1..3
    pts = [[x - 4, y - 1], [x + 3, y - 2], [x + 9, y], [x + 9, y + 7], [x + 13, y + 10], [x + 25, y + 12], [x + 33, y + 15], [x + 34, y + 21], [x + 33, y + 30]]
    linea(pts[:(4, 7, 9)[tramo - 1]], '#a62a28')


def mesa_puesta():
    P([[112, 150], [248, 150], [258, 163], [102, 163]], '#b57c50'); P([[112, 150], [248, 150], [249, 152], [111, 152]], '#d09a62')
    R(102, 163, 157, 4, '#6b452c'); R(108, 167, 6, 13, '#4a2c1e'); R(247, 167, 6, 13, '#4a2c1e')
    # sopa, platillos, palillos y vaso
    P([[205, 148], [224, 148], [221, 155], [208, 155]], '#efe8d8'); R(205, 148, 19, 1, '#4a4038'); R(206, 149, 17, 1, '#8a6248')
    for x, c in ((140, '#74883c'), (156, '#c8703a'), (232, '#dcbc84')):
        P([[x - 6, 153], [x + 7, 153], [x + 5, 156], [x - 4, 156]], '#efe8d8'); R(x - 4, 152, 9, 2, c)
    P([[188, 158], [204, 157], [204, 158], [188, 159]], '#dcbc84'); P([[188, 160], [204, 159], [204, 160], [188, 161]], '#dcbc84')
    R(123, 146, 7, 9, '#cfe3e6'); R(124, 149, 5, 5, '#8fb6c2')


def dormitorio():
    R(0, 0, W, 124, '#76707a')
    for x in range(4, W, 14):
        R(x, 6, 1, 118, '#6a6470')
    R(0, 0, W, 6, '#2b2029')
    R(0, 124, W, 56, '#8a5f42')
    for y in (133, 146, 163):
        R(0, y, W, 1, '#5a3a28')
    for x in (30, 96, 250, 300):
        R(x, 124, 1, 56, '#5a3a28')
    R(0, 121, W, 3, '#4a3428')
    ventana(8, 20, False)
    # mesilla (el reloj se pinta despues de iluminar: tiene luz propia)
    R(66, 100, 24, 30, '#6b452c'); R(64, 98, 28, 3, '#94673f'); R(69, 106, 18, 9, '#4a2c1e'); R(76, 109, 4, 2, '#dcbc84'); R(69, 118, 18, 9, '#4a2c1e')
    R(69, 88, 18, 10, '#120d16')
    # puerta
    R(264, 34, 44, 92, '#4a3428'); R(268, 38, 36, 86, '#6b452c')
    P([[272, 44], [300, 44], [300, 76], [272, 76]], '#5a3a28'); P([[272, 84], [300, 84], [300, 118], [272, 118]], '#5a3a28'); R(271, 80, 3, 4, '#dcbc84')
    R(268, 124, 36, 2, '#120d16')
    P([[268, 126], [304, 126], [314, 141], [258, 141]], '#9fb0b2')      # la luz fria que entra por debajo
    # cama: su lado (derecha) vacio, con la manta retirada
    R(96, 62, 138, 42, '#5a4032'); R(94, 60, 142, 3, '#74482c')
    for x in (130, 164, 198):
        R(x, 64, 1, 38, '#4a3428')
    for x in (104, 170):
        R(x, 87, 56, 14, '#dcd8ca'); R(x + 1, 86, 54, 1, '#dcd8ca'); R(x, 99, 56, 2, '#a7a59c')
    R(190, 91, 16, 5, '#a7a59c'); R(192, 92, 12, 3, '#c9c5b8')
    P([[96, 101], [234, 101], [236, 109], [94, 109]], '#e4e2d6')
    P([[94, 109], [236, 109], [250, 154], [80, 154]], '#31496a'); P([[94, 109], [236, 109], [237, 113], [93, 113]], '#587596')
    P([[168, 109], [236, 109], [243, 132], [206, 132]], '#e4e2d6'); P([[176, 114], [228, 114], [229, 115], [177, 115]], '#a9b1ac')
    P([[206, 132], [243, 132], [245, 139], [200, 139]], '#587596'); P([[168, 109], [206, 132], [200, 139], [164, 111]], '#1c2d48')
    R(80, 154, 170, 14, '#1c2d48'); R(80, 154, 170, 1, '#31496a'); R(83, 168, 5, 6, '#2c1a14'); R(242, 168, 5, 6, '#2c1a14')
    # zapatillas de el
    R(60, 160, 10, 4, '#4c4650'); R(72, 162, 10, 4, '#4c4650')


def dormitorio_luces():         # despues de iluminar
    R(268, 124, 36, 2, '#f2f5e6'); R(266, 126, 40, 1, '#cfe3d2')
    d = {'4': ('101', '101', '111', '001', '001'), '0': ('111', '101', '101', '101', '111')}
    for k, ch in enumerate('400'):
        for j, fila in enumerate(d[ch]):
            for i, v in enumerate(fila):
                if v == '1':
                    R(71 + k * 4 + (2 if k else 0) + i, 91 + j, 1, 1, '#d04a3c')
    R(75, 92, 1, 1, '#d04a3c'); R(75, 94, 1, 1, '#d04a3c')


def marido_acostado():
    E(132, 90, 8, 4, '#120d16'); E(132, 94, 6, 4, '#dcaa8a'); R(126, 97, 13, 1, '#b88068')
    P([[112, 109], [154, 109], [162, 154], [104, 154]], '#587596'); P([[112, 109], [124, 109], [118, 154], [104, 154]], '#31496a')
    P([[112, 102], [154, 102], [156, 110], [110, 110]], '#e4e2d6'); P([[140, 112], [148, 112], [154, 150], [146, 150]], '#31496a')


# El bulto: alguien bajo la manta, vuelto hacia el otro lado. Solo pelo sobre la almohada.
def bulto():
    P([[164, 108], [237, 108], [250, 154], [160, 154]], '#31496a')
    E(193, 93, 7, 5, '#17121a')                 # la nuca, y la melena larga cayendo por la almohada
    P([[190, 88], [200, 88], [216, 90], [224, 94], [226, 99], [212, 100], [196, 99], [188, 97]], '#17121a')
    for a, b in ((196, 90), (202, 92), (209, 94)):
        linea([[a, b], [a + 12, b + 4]], '#2e2734')
    linea([[204, 91], [220, 95]], '#5b5666')
    P([[176, 100], [228, 100], [232, 110], [172, 110]], '#e4e2d6'); P([[206, 99], [225, 99], [227, 103], [210, 103]], '#17121a')
    P([[174, 108], [230, 108], [244, 154], [170, 154]], '#587596')
    P([[174, 108], [190, 108], [184, 154], [170, 154]], '#31496a'); P([[212, 112], [222, 112], [234, 150], [222, 150]], '#31496a')
    P([[194, 116], [206, 114], [212, 128], [198, 132]], '#6b86a6')


def mancha():                   # pequena, plana, de un rojo muy oscuro
    E(205, 127, 4, 2, '#74191d'); R(207, 129, 4, 1, '#74191d')


def puerta_dormitorio(estado):  # 0 abierta, 1 cerrandose, 2 cerrada
    R(18, 30, 46, 102, '#5a4032')
    if estado == 2:
        R(22, 34, 38, 98, '#6b452c'); P([[26, 42], [56, 42], [56, 80], [26, 80]], '#5a3a28'); P([[26, 90], [56, 90], [56, 126], [26, 126]], '#5a3a28')
        R(54, 83, 3, 5, '#dcbc84'); R(22, 34, 1, 98, '#4a2c1e')
        return
    R(22, 34, 38, 98, '#17121a')
    a = 18 if estado else 7
    P([[22, 34], [22 + a, 34 + a * .28], [22 + a, 132 + a * .28], [22, 132]], '#6b452c')
    if estado:
        P([[26, 44], [37, 47], [37, 82], [26, 80]], '#5a3a28'); P([[26, 90], [37, 92], [37, 128], [26, 126]], '#5a3a28'); R(36, 86, 2, 4, '#dcbc84')
    else:
        R(27, 86, 2, 4, '#dcbc84')


def pasillo(puerta=0):
    R(0, 0, W, 132, '#a8937c'); R(0, 0, W, 6, '#3c2c24')
    for x in range(6, W, 12):
        R(x, 6, 1, 84, '#9a856e')
    R(0, 90, W, 42, '#6b5a4c'); R(0, 90, W, 2, '#8a7a66')
    for x in range(0, W, 30):
        R(x, 92, 1, 38, '#5a4a3e')
    suelo_madera()
    P([[262, 132], [304, 132], [262, 180], [120, 180]], '#9fb0b2')      # la franja de luz fria en el suelo
    for y in (139, 150, 165):
        R(0, y, W, 1, '#5a3a28')
    puerta_dormitorio(puerta)
    # foto de boda: dos figuras sin cara
    R(98, 40, 34, 28, '#4a3428'); R(101, 43, 28, 22, '#c8b896')
    P([[105, 65], [106, 54], [112, 54], [113, 65]], '#2b2029'); E(109, 51, 2, 2, '#8a5a4c'); R(107, 48, 5, 2, '#120d16')
    P([[115, 65], [117, 54], [122, 54], [125, 65]], '#f2f5e6'); E(120, 51, 2, 2, '#8a5a4c'); R(117, 48, 6, 3, '#120d16')
    # zapatero
    R(152, 102, 62, 30, '#6b452c'); R(150, 100, 66, 3, '#94673f'); R(182, 104, 1, 28, '#4a2c1e'); R(170, 114, 6, 2, '#dcbc84'); R(189, 114, 6, 2, '#dcbc84')
    R(160, 94, 12, 6, '#2b2029'); R(196, 96, 9, 4, '#8a4a40')
    R(222, 128, 11, 4, '#17121a'); R(236, 129, 11, 4, '#17121a')
    # la cocina, al fondo: de ahi sale la luz
    R(258, 28, 50, 104, '#5a4032'); R(262, 32, 42, 100, '#6f9c96')
    for y in range(60, 100, 8):
        for x in range(262, 304, 10):
            R(x, y, min(9, 304 - x), 7, '#86b3aa')
    R(262, 112, 42, 20, '#9fb0b2'); R(262, 110, 42, 2, '#7d8a88')


# La sombra de ella, quieta, tendida sobre la franja de luz. Mas grande cuanto mas cerca esta de la nevera.
# Una mujer de pie: dos piernas cortas y gruesas que nacen en el umbral, camison ancho por abajo, hombros, y la cabeza con su melena.
def sombra_pasillo(escala):
    fig = [(-12, 0), (-3, 0), (-3, 16), (3, 16), (3, 0), (12, 0), (12, 16), (23, 16), (19, 34), (15, 50), (14, 58), (11, 60), (6, 64),
           (10, 70), (10, 79), (8, 85), (4, 89), (-4, 89), (-8, 85), (-10, 79), (-10, 70), (-6, 64), (-11, 60), (-14, 58), (-15, 50), (-19, 34), (-23, 16), (-12, 16)]
    P([[283 + u * escala * .85 - v * escala * .36, 133 + v * escala * .5 + u * escala * .04] for u, v in fig], '#1d1520')


def retrato(b):                 # del demo: -4 juzga, 0 duda, 2 mira, 5 ve
    global g
    g = Lienzo(32, 32)
    R(0, 0, 32, 32, '#4a1016' if b < 0 else '#445428' if b > 2 else '#2b4d50')
    for y in range(0, 32, 2):
        R((y % 4) / 2, y, 32, 1, '#74191d' if b < 0 else '#74883c' if b > 2 else '#44706c')
    P([[2, 32], [5, 26], [12, 23], [20, 23], [27, 26], [30, 32]], '#2b2029'); P([[12, 22], [20, 22], [21, 25], [16, 31], [11, 25]], '#cfe3d2')
    P([[15, 25], [17, 25], [18, 32], [14, 32]], '#74191d'); P([[8, 7], [23, 7], [24, 15], [21, 22], [17, 25], [14, 25], [10, 22], [7, 15]], '#dcaa8a')
    P([[19, 7], [23, 7], [24, 15], [21, 22], [17, 25], [20, 16]], '#b88068')
    P([[6, 14], [6, 6], [10, 3], [21, 2], [25, 6], [25, 14], [23, 12], [22, 8], [11, 8], [8, 12]], '#120d16')
    R(14, 20, 5, 1, '#5b3a35')
    if b < 0:
        R(18, 19, 2, 1, '#5b3a35')
    R(7, 12, 8, 6, '#120d16'); R(17, 12, 8, 6, '#120d16'); R(15, 14, 2, 1, '#120d16')
    gl = '#f2f5e6' if b < -2 else '#9dc0b0' if b < 1 else '#f0cfb0'
    R(8, 13, 6, 4, gl); R(18, 13, 6, 4, gl)
    if b >= -2:
        c = '#44706c' if b < 1 else '#120d16'
        R(10, 14, 2, 2, c); R(20, 14, 2, 2, c)
    if b < 1:
        R(8, 13, 2, 1, '#f2f5e6'); R(18, 13, 2, 1, '#f2f5e6')
    if b > 3:
        R(9, 18, 1, 3, '#cfe3d2')
    m = Image.new('RGB', (38, 38), tuple(hexc(UI['edge'])))    # el marco de 3 px del demo
    m.paste(Image.fromarray(g.a), (3, 3))
    return m


# ===================== luces =====================

def luz_noche(x, y):
    l, w, a = lamp(x, y, 206, 96, 70) * 1.25, lamp(x, y, 57, 45, 40) * .28, .1
    return [a + l * .92 + w * .5, a + l * 1.04 + w * .8, a * .9 + .06 + l + w * 1.3]


def luz_sol(x, y):
    l = lamp(x, y, 57, 50, 120) * .75
    m = lamp(x, y, 180, 150, 60) * .3      # el sol tambien da en la mesa
    return [.6 + l * .95 + m, .58 + l * .9 + m, .54 + l * .75 + m * .9]


def luz_dormitorio(x, y):
    w, d, a = lamp(x, y, 37, 49, 70) * .5, lamp(x, y, 286, 132, 22) * 1.2, .2
    return [a + w * .5 + d * .82, a + w * .8 + d, a * 1.1 + .05 + w * 1.25 + d * 1.1]


def luz_pasillo(x, y):
    l, a, p = lamp(x, y, 283, 96, 58) * 1.3, .17, lamp(x, y, 44, 84, 50) * .5
    return [a + l * .8 + p * .8, a + l * 1.0 + p * .9, a * .9 + .06 + l * 1.1 + p * 1.1]


NOCHE = lambda x, y: [.44, .48, .56]       # luz fija para las figuras que andan
DIA = lambda x, y: [.76, .73, .68]


# ===================== exportar =====================

POS = []        # nombre, ancho, alto, x, y de la esquina inferior izquierda (como las pide AGS)


def render(base, luz, sp=26, extra=None, despues=None):
    global g
    g = Lienzo()
    base()
    if extra:
        g.rec = True; extra(); g.rec = False
    m = g.m.copy()
    finish(luz, sp)
    if despues:
        despues()
    return g.a.copy(), m


def guardar(carpeta, nombre, im):
    d = os.path.join(SALIDA, carpeta)
    os.makedirs(d, exist_ok=True)
    im.save(os.path.join(d, nombre + '.png'))
    return im


def fondo(nombre, a):
    return guardar('fondos', nombre, Image.fromarray(a))


def sprite(nombre, a, m):
    ys, xs = np.where(m)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    im = Image.fromarray(np.dstack([a, m.astype(np.uint8) * 255])[y0:y1, x0:x1], 'RGBA')
    POS.append((nombre, x1 - x0, y1 - y0, x0, y1))
    return guardar('sprites', nombre, im)


def recorte(nombre, a, x0, y0, x1, y1):
    m = np.zeros((H, W), bool); m[y0:y1, x0:x1] = True
    return sprite(nombre, a, m)


UI = dict(ground='#1c0b10', panel='#3a1219', deep='#260b11', edge='#6d2a30', bone='#ecdfc4', dim='#c39c8c',
          meat='#d8443c', leaf='#a9bf5a', tragar='#f08070', voz='#f3a090', ella='#d5e39a', elegido='#2a0c12')


def letra():
    return ImageFont.truetype(FUENTE, 20)       # VT323 es nativa a 20 px: 8 px por letra


def panel(estado, baro=0, texto='', cara=None, opciones=(), barra=1.0, sigue=False):
    im = Image.new('RGB', (320, 60), tuple(hexc(UI['panel'])))
    d = ImageDraw.Draw(im); d.fontmode = '1'
    f = letra()
    c = lambda k: tuple(hexc(UI[k]))
    d.rectangle((0, 0, 319, 0), fill=c('edge'))

    def boton(x, y, w, h, t, fondo_, borde, tinta):
        d.rectangle((x, y, x + w - 1, y + h - 1), fill=c(fondo_), outline=c(borde))
        d.text((x + (w - len(t) * 8) // 2, y + (h - 18) // 2 - 2), t, font=f, fill=c(tinta))
    if estado == 'decision':
        if barra is not None:
            d.rectangle((4, 4, 4 + int(311 * barra), 9), fill=c('meat'))
        ys = {1: (20,), 2: (14, 37), 3: (2, 21, 40)}[len(opciones)]
        for y, t in zip(ys, opciones):
            boton(4, y, 312, 18 if len(opciones) == 3 else 20, t, 'deep', 'edge', 'tragar' if t == 'Tragar' else 'bone')
        return im
    im.paste(cara, (4, 18))
    if estado == 'narra':       # hasta tres lineas; el barometro se oculta para usar todo el ancho
        import textwrap
        for k, ln in enumerate(textwrap.wrap(texto, 33)[:3]):
            d.text((48, 1 + k * 18), ln, font=f, fill=c('bone'))
        if sigue:               # la frase no cabia: continua con un clic
            d.polygon([(306, 51), (314, 51), (310, 55)], fill=c('dim'))
        return im
    else:
        d.text((4, -2), texto, font=f, fill=c('dim'))
        on = estado == 'relato'
        for (x, y, w, t) in ((46, 18, 46, 'Mirar'), (94, 18, 54, 'Hablar'), (46, 39, 46, 'Tomar'), (94, 39, 54, 'Usar')):
            if on and t == 'Mirar':
                boton(x, y, w, 18, t, 'bone', 'bone', 'elegido')
            else:
                boton(x, y, w, 18, t, 'deep', 'edge', 'bone' if on else 'edge')
        if on:
            boton(152, 18, 54, 39, 'Tragar', 'deep', 'meat', 'tragar')
        else:
            boton(152, 18, 54, 39, 'Tragar', 'deep', 'edge', 'edge')
        for i in range(4):
            d.rectangle((211 + i * 26, 18, 211 + i * 26 + 23, 33), fill=c('deep'))
    for i in range(13):
        k = i - 6
        col = 'bone' if k == 0 else 'meat' if baro < 0 and baro <= k < 0 else 'leaf' if 0 < k <= baro else 'deep'
        d.rectangle((211 + i * 8, 36, 217 + i * 8, 41), fill=c(col))
    d.text((211, 39), 'Juzgas', font=f, fill=c('dim'))
    d.text((314 - 24, 39), 'Ves', font=f, fill=c('dim'))
    return im


def frase(im, texto, quien, y=2):       # frase corta en la escena: la voz o ella
    import textwrap
    d = ImageDraw.Draw(im); d.fontmode = '1'
    f = letra()
    for k, ln in enumerate(textwrap.wrap(texto, 38)):
        x, yy = (320 - len(ln) * 8) // 2, y + k * 16
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            d.text((x + dx, yy + dy), ln, font=f, fill=(8, 6, 10))
        d.text((x, yy), ln, font=f, fill=tuple(hexc(UI[quien])))


def celda(nombre, a, m, x0, y0, x1, y1):       # todos los fotogramas de una animacion, con el mismo tamano
    im = Image.fromarray(np.dstack([a, m.astype(np.uint8) * 255])[y0:y1, x0:x1], 'RGBA')
    POS.append((nombre, x1 - x0, y1 - y0, x0, y1))
    return guardar('sprites', nombre, im)


# sprites: nombre (en su sitio) o (nombre, x del centro, y de los pies, voltear)
def maqueta(nombre, fondo_im, sprites, pan, hablan=None):
    im = Image.new('RGB', (320, 240), (0, 0, 0))
    if fondo_im:
        im.paste(fondo_im, (0, 0))
    pos = {p[0]: p for p in POS}
    for s in sprites:
        if isinstance(s, str):
            sp = Image.open(os.path.join(SALIDA, 'sprites', s + '.png'))
            im.paste(sp, (pos[s][3], pos[s][4] - pos[s][2]), sp)
        else:
            sp = Image.open(os.path.join(SALIDA, 'sprites', s[0] + '.png'))
            if s[3]:
                sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
            im.paste(sp, (s[1] - sp.width // 2, s[2] - sp.height), sp)
    if hablan:
        frase(im, *hablan)
    im.paste(pan, (0, 180))
    return guardar('maquetas', nombre, im)


def gif(nombre, nombres, ms, fondo_):
    pos = {p[0]: p for p in POS}
    x0 = min(pos[n][3] for n in nombres); x1 = max(pos[n][3] + pos[n][1] for n in nombres)
    y0 = min(pos[n][4] - pos[n][2] for n in nombres); y1 = max(pos[n][4] for n in nombres)
    cuadros = []
    for n in nombres:
        im = Image.new('RGB', (x1 - x0 + 8, y1 - y0 + 8), tuple(hexc(fondo_)))
        sp = Image.open(os.path.join(SALIDA, 'sprites', n + '.png'))
        im.paste(sp, (pos[n][3] - x0 + 4, pos[n][4] - pos[n][2] - y0 + 4), sp)
        cuadros.append(im)
    d = os.path.join(SALIDA, 'gifs'); os.makedirs(d, exist_ok=True)
    ms = ms if isinstance(ms, list) else [ms] * len(cuadros)
    for suf, k in (('', 1), ('_x3', 3)):
        cs = [c.resize((c.width * k, c.height * k), Image.NEAREST) for c in cuadros]
        cs[0].save(os.path.join(d, nombre + suf + '.gif'), save_all=True, append_images=cs[1:], duration=ms, loop=0, disposal=2)


def hoja(nombre, piezas, columnas, escala, celda, fondo_=(70, 40, 80)):
    f = ImageFont.truetype(FUENTE, 16)
    cw, ch = celda[0] * escala + 8, celda[1] * escala + 22
    im = Image.new('RGB', (cw * columnas, ch * ((len(piezas) + columnas - 1) // columnas)), fondo_)
    d = ImageDraw.Draw(im)
    for i, (t, p) in enumerate(piezas):
        x, y = i % columnas * cw + 4, i // columnas * ch
        d.text((x, y + 2), t, font=f, fill=(236, 223, 196))
        p = p.convert('RGBA'); p = p.resize((p.width * escala, p.height * escala), Image.NEAREST)
        im.paste(p, (x, y + 20), p)
    return guardar('hojas', nombre, im)


def main():
    S = {}
    negro = lambda: R(0, 0, W, H, '#000000')
    # ---- cocina de noche ----
    noche = lambda n=1: (lambda: kitchen(nevera=n))
    a, _ = render(noche(1), luz_noche)
    S['cocina_noche'] = fondo('cocina_noche', a)
    for n, nom, x1 in ((1, 'nevera_1', 256), (2, 'nevera_2', 256), (3, 'nevera_2_mas_abierta', 274)):
        a, _ = render(noche(n), luz_noche)
        S[nom] = recorte(nom, a, 178, 26, x1, 152)
    sombra1 = [[142, 152], [162, 152], [96, 180], [30, 180]]
    sombra2 = [[158, 146], [178, 146], [112, 180], [42, 180]]
    for nom, pts in (('sombra_1', sombra1), ('sombra_2', sombra2)):
        S[nom] = sprite(nom, *render(noche(1), luz_noche, extra=lambda: P(pts, '#3a2620')))
    for b in (0, 1):
        S['ella_1_%d' % b] = celda('ella_1_%d' % b, *render(noche(1), luz_noche, extra=lambda: standing(152, 68, b)), 134, 66, 172, 156)
        S['ella_2_%d' % b] = celda('ella_2_%d' % b, *render(noche(2), luz_noche, extra=lambda: standing(168, 62, b)), 150, 60, 188, 150)
    for k in range(1, 6):
        a, m = render(noche(1), luz_noche, extra=lambda: standing(152, 68, 0, k))
        S['giro_%d' % k] = celda('giro_%d' % k, a, m, 134, 66, 172, 156)
    a, m = render(noche(1), luz_noche, extra=lambda: standing(152, 68, 0))
    S['giro_0'] = celda('giro_0', a, m, 134, 66, 172, 156)
    S['gota'] = sprite('gota', *render(noche(3), luz_noche, extra=lambda: (R(176, 120, 2, 3, '#d04a3c'), R(176, 119, 1, 1, '#d04a3c'))))
    S['charco'] = sprite('charco', *render(noche(3), luz_noche, extra=lambda: (E(176, 149, 5, 1, '#a62a28'), R(170, 148, 3, 1, '#a62a28'))))
    # ---- el desayuno ----
    def dia(hora=None):
        kitchen(dia=True, nevera=0, hora=hora, colgado='camisa'); mesa_puesta()
    a, _ = render(dia, luz_sol, 22)
    S['desayuno'] = fondo('desayuno', a)
    a, _ = render(lambda: dia((5, 3)), luz_sol, 22)
    S['reloj_las_cuatro'] = recorte('reloj_las_cuatro', a, 101, 19, 124, 42)
    for b in (0, 1):
        S['ella_dia_%d' % b] = celda('ella_dia_%d' % b, *render(dia, luz_sol, 22, extra=lambda: standing(92, 60, b)), 74, 58, 112, 148)
    for k in (0, 1, 2, 3):
        a, m = render(dia, luz_sol, 22, extra=lambda: standing(92, 60, 0, k))
        S['giro_dia_%d' % k] = celda('giro_dia_%d' % k, a, m, 74, 58, 112, 148)
    S['arroz_lleno'] = sprite('arroz_lleno', *render(dia, luz_sol, 22, extra=lambda: cuenco(176, 147, 6)))
    S['arroz_medio'] = sprite('arroz_medio', *render(dia, luz_sol, 22, extra=lambda: cuenco(176, 147, 3)))
    for k in (1, 2, 3):
        a, m = render(dia, luz_sol, 22, extra=lambda: (cuenco(176, 147, 2), hilo(176, 147, k)))
        S['arroz_hilo_%d' % k] = celda('arroz_hilo_%d' % k, a, m, 166, 143, 212, 179)
    # ---- dormitorio ----
    a, _ = render(dormitorio, luz_dormitorio, despues=dormitorio_luces)
    S['dormitorio'] = fondo('dormitorio', a)
    for nom, fn in (('marido_acostado', marido_acostado), ('bulto', bulto)):
        S[nom] = sprite(nom, *render(dormitorio, luz_dormitorio, extra=fn))
    S['mancha'] = sprite('mancha', *render(lambda: (dormitorio(), bulto()), lambda x, y: [.5, .5, .5], extra=mancha))
    # ---- pasillo: fondo, puerta en tres estados, la sombra de ella ----
    a, _ = render(pasillo, luz_pasillo)
    S['pasillo'] = fondo('pasillo', a)
    for k, nom in enumerate(('puerta_abierta', 'puerta_cerrandose', 'puerta_cerrada')):
        a, _ = render(lambda: pasillo(k), luz_pasillo)
        S[nom] = recorte(nom, a, 16, 28, 66, 140)
    for k, e in ((1, .84), (2, 1.0)):
        S['sombra_pasillo_%d' % k] = sprite('sombra_pasillo_%d' % k, *render(pasillo, luz_pasillo, extra=lambda: sombra_pasillo(e)))
    # ---- las figuras que andan, de noche y de dia ----
    for luz, suf in ((NOCHE, 'noche'), (DIA, 'dia')):
        def cel(nom, fn, x0, y0, x1, y1):
            a, m = render(negro, luz, 20, extra=fn)
            S[nom + '_' + suf] = celda(nom + '_' + suf, a, m, x0, y0, x1, y1)
        for f in range(4):
            cel('marido_espaldas_%d' % f, lambda: hombre_espaldas(160, 60, f), 140, 58, 180, 156)
        cel('marido_perfil_quieto', lambda: hombre_perfil(160, 60), 136, 58, 184, 156)
        for i in range(6):
            cel('marido_perfil_%d' % i, lambda: hombre_perfil(160, 60, i), 136, 58, 184, 156)
            cel('ella_perfil_%d' % i, lambda: ella_perfil(160, 64, i), 140, 62, 180, 154)
        cel('ella_llevada', lambda: ella_perfil(160, 64, None, True), 140, 62, 188, 154)
        for i in range(6):
            cel('ella_llevada_%d' % i, lambda: ella_perfil(160, 64, i, True), 140, 62, 188, 154)
    a, m = render(negro, DIA, 20, extra=lambda: hombre_sentado(146, 113))
    S['marido_sentado_dia'] = celda('marido_sentado_dia', a, m, 128, 111, 164, 180)
    # ---- interfaz ----
    caras = {n: guardar('interfaz', 'retrato_' + n, retrato(b)) for n, b in (('juzga', -4), ('duda', 0), ('mira', 2), ('ve', 5))}
    # La barra de tiempo, llena, y la marca de «continua con un clic» de la narracion.
    guardar('interfaz', 'barra', Image.new('RGBA', (312, 6), tuple(hexc(UI['meat'])) + (255,)))
    marca = Image.new('RGBA', (9, 5), (0, 0, 0, 0))
    for fila in range(5):
        for col in range(fila, 9 - fila):
            marca.putpixel((col, fila), tuple(hexc(UI['dim'])) + (255,))
    guardar('interfaz', 'sigue', marca)
    with open(os.path.join(SALIDA, 'interfaz', 'colores.txt'), 'w', encoding='utf-8') as f:
        f.write('Colores de la interfaz del demo. El numero es el que pide AGS (RGB565).\n')
        usos = dict(ground='fondo del menu', panel='panel y botones', deep='huecos, casillas vacias', edge='bordes y verbos apagados',
                    bone='texto, casilla central, verbo elegido', dim='linea de accion, Juzgas y Ves', meat='barra de tiempo, casillas de Juzgas',
                    leaf='casillas de Ves', tragar='texto de Tragar', voz='la voz razonable', ella='Yeong-hye', elegido='texto del verbo elegido')
        for k, v in UI.items():
            r, gg, b = hexc(v)
            f.write('%-8s %s  %5d  %s\n' % (k, v, (r >> 3) << 11 | (gg >> 2) << 5 | b >> 3, usos[k]))
    with open(os.path.join(SALIDA, 'sprites', 'posiciones.txt'), 'w', encoding='utf-8') as f:
        f.write('nombre ancho alto x y   (x, y = esquina inferior izquierda en la escena de 320 x 180)\n')
        for p in POS:
            f.write('%s %d %d %d %d\n' % p)
    # ---- animaciones ----
    oscuro, claro = '#2b2029', '#a8937c'
    gif('giro_noche', ['giro_%d' % k for k in range(6)], [700, 600, 650, 700, 800, 1600], oscuro)
    gif('giro_dia', ['giro_dia_%d' % k for k in range(4)], [700, 600, 700, 1200], claro)
    gif('ella_respira', ['ella_1_0', 'ella_1_1'], 900, oscuro)
    gif('hilo', ['arroz_medio', 'arroz_hilo_1', 'arroz_hilo_2', 'arroz_hilo_3'], [700, 700, 700, 1500], '#94673f')
    gif('puerta_dormitorio', ['puerta_abierta', 'puerta_cerrandose', 'puerta_cerrada'], [900, 350, 1200], oscuro)
    for suf, col in (('noche', oscuro), ('dia', claro)):
        gif('marido_perfil_' + suf, ['marido_perfil_%d_%s' % (i, suf) for i in range(6)], 130, col)
        gif('marido_espaldas_' + suf, ['marido_espaldas_%d_%s' % (i, suf) for i in range(4)], 180, col)
        gif('ella_perfil_' + suf, ['ella_perfil_%d_%s' % (i, suf) for i in range(6)], 170, col)
    # ---- maquetas ----
    duda = caras['duda']
    M = [
        ('1. Despierta', maqueta('01', S['dormitorio'], ['marido_acostado'], panel('narra', 0, 'Su lado de la cama está frío.', duda))),
        ('2. Pasillo, primera vez: la sombra de ella', maqueta('02', S['pasillo'], ['sombra_pasillo_1', ('marido_perfil_quieto_noche', 84, 172, 0)],
                                                                panel('narra', 0, 'Hay luz en la cocina. No es la del techo.', duda))),
        ('3. Pasillo, segunda vez: la sombra, más cerca', maqueta('03', S['pasillo'], ['sombra_pasillo_2', ('marido_perfil_1_noche', 110, 172, 0)],
                                                                   panel('apagado', -2, '', duda))),
        ('4. Cocina: el marido en escena', maqueta('04', S['cocina_noche'], ['sombra_1', 'ella_1_0', ('marido_espaldas_0_noche', 262, 174, 0)],
                                                    panel('relato', 0, 'Mirar a ella', duda))),
        ('5. La voz apaga los verbos', maqueta('05', S['cocina_noche'], ['sombra_1', 'ella_1_0', ('marido_espaldas_0_noche', 262, 174, 0)], panel('apagado', 0, '', duda),
                                               ('Son las cuatro. Esto no es normal. Déjame ayudarte.', 'voz'))),
        ('6. Decisión', maqueta('06', S['cocina_noche'], ['sombra_1', 'ella_1_0', ('marido_espaldas_0_noche', 262, 174, 0)],
                                 panel('decision', opciones=('Llevarla a la cama', 'Sacudirla'), barra=.7))),
        ('7. Sacudirla: último fotograma', maqueta('07', S['cocina_noche'], ['sombra_1', 'giro_5', ('marido_perfil_quieto_noche', 196, 164, 1)], panel('apagado', -2, '', duda))),
        ('8. Llevarla a la cama', maqueta('08', S['cocina_noche'], [('ella_llevada_noche', 226, 166, 0), ('marido_perfil_2_noche', 262, 170, 0)], panel('apagado', 0, '', duda))),
        ('9. El desayuno', maqueta('09', S['desayuno'], ['ella_dia_0', 'arroz_lleno', 'marido_sentado_dia'], panel('narra', 0, '¿Ves? No era nada.', duda))),
        ('10. El hilo y las cuatro', maqueta('10', S['desayuno'], ['reloj_las_cuatro', 'giro_dia_3', 'arroz_hilo_3', 'marido_sentado_dia'],
                                             panel('apagado', 0, '', duda), ('La de siempre.', 'ella', 44))),
        ('11. Segunda vez: más carne, más cerca', maqueta('11', S['cocina_noche'], ['nevera_2', 'sombra_2', 'ella_2_0', ('marido_espaldas_0_noche', 262, 174, 0)],
                                                           panel('narra', -2, 'Ya le he puesto la mano en el hombro. Sé lo fría que está.', duda))),
        ('12. No elegir: se abre sola', maqueta('12', S['cocina_noche'], ['nevera_2_mas_abierta', 'sombra_2', 'ella_2_0', 'gota', 'charco', ('marido_espaldas_0_noche', 286, 174, 0)],
                                                panel('narra', 0, 'Que alguien cierre eso.', duda))),
        ('13. Volver a la cama', maqueta('13', S['dormitorio'], ['marido_acostado', 'bulto', 'mancha'], panel('narra', -3, 'Entonces, ¿quién está en la cocina?', caras['juzga']))),
        ('14. Lo que ocurre: pasa a su lado', maqueta('14', S['cocina_noche'], ['nevera_2', ('ella_perfil_1_noche', 236, 168, 0), ('marido_espaldas_0_noche', 262, 174, 0)],
                                                       panel('narra', 0, 'Es solo un sueño.', duda))),
        ('15. Segunda decisión sin límite: Tragar', maqueta('15', S['cocina_noche'], ['nevera_2', 'sombra_2', 'ella_2_0', ('marido_espaldas_0_noche', 262, 174, 0)],
                                                             panel('decision', opciones=('Llamarla por su nombre', 'Volver a la cama', 'Tragar'), barra=None))),
    ]
    hoja('1_maquetas', M, 3, 2, (320, 240))
    hoja('2_fondos', [(n, S[n]) for n in ('cocina_noche', 'desayuno', 'dormitorio', 'pasillo')], 2, 3, (320, 180))
    hoja('3_ella', [(n, S[n]) for n in ['ella_1_0', 'ella_2_0'] + ['giro_%d' % k for k in range(1, 6)] + ['ella_dia_0'] + ['giro_dia_%d' % k for k in (1, 2, 3)]
                    + ['ella_perfil_%d_noche' % i for i in range(6)] + ['ella_llevada_noche'] + ['ella_perfil_%d_dia' % i for i in range(6)] + ['ella_llevada_dia']
                    + ['ella_llevada_%d_noche' % i for i in range(6)]], 7, 3, (48, 92))
    hoja('4_marido', [(n, S[n]) for n in ['marido_espaldas_%d_noche' % i for i in range(4)] + ['marido_perfil_quieto_noche'] + ['marido_perfil_%d_noche' % i for i in range(6)]
                      + ['marido_espaldas_%d_dia' % i for i in range(4)] + ['marido_perfil_quieto_dia'] + ['marido_perfil_%d_dia' % i for i in range(6)] + ['marido_sentado_dia']], 11, 3, (48, 98))
    hoja('5_objetos', [(n, S[n]) for n in ('nevera_1', 'nevera_2', 'nevera_2_mas_abierta', 'puerta_abierta', 'puerta_cerrandose', 'puerta_cerrada', 'arroz_lleno', 'arroz_medio',
                                           'arroz_hilo_1', 'arroz_hilo_2', 'arroz_hilo_3', 'reloj_las_cuatro', 'marido_acostado', 'bulto', 'mancha',
                                           'sombra_pasillo_1', 'sombra_pasillo_2', 'gota', 'charco')], 6, 3, (94, 128))
    I = [('juzga  (-6 a -3)', panel('apagado', -4, '', caras['juzga'])), ('duda  (-2 a 0)', panel('relato', -1, 'Mirar la nevera', duda)),
         ('mira  (1 a 3)', panel('relato', 2, 'Hablar con ella', caras['mira'])), ('ve  (4 a 6)', panel('narra', 5, 'No me dijo cuál. No se lo pregunté.', caras['ve'])),
         ('decisión', panel('decision', opciones=('Llevarla a la cama', 'Sacudirla'), barra=.55)), ('un solo botón', panel('decision', opciones=('¿Qué te pasa?',), barra=None)),
         ('narración larga: primera parte', panel('narra', 0, 'Le toco el hombro para que me deje el grifo. Se aparta.', duda, sigue=True)),
         ('narración larga: tras el clic', panel('narra', 0, 'Nunca hubo que pedirle las cosas dos veces.', duda))]
    hoja('6_interfaz', I + [('retrato ' + n, caras[n]) for n in caras], 2, 3, (320, 60))
    print(len(POS), 'sprites')


if __name__ == '__main__':
    main()
