# Arte de la escena 1.3 (pesadilla: el granero). Misma tecnica que la 1.2:
# se dibuja plano, se ilumina pixel a pixel y se reduce a la misma paleta con tramado Bayer 4x4.
# Uso:  python arte_1_3.py      -> escribe PNG en arte/1_3/
# Vista en primera persona, 320 x 180. La cara de ella no existe: en el charco es un ovalo sin rasgos.
# Arbol, puerta, piezas y charco salen como sprites sueltos y con variantes, para la 1.5 y la 1.12.
import math, os
import numpy as np
from PIL import Image, ImageDraw

import arte_1_2 as A
from arte_1_2 import R, P, E, linea, lamp, hexc, W, H, BAYER

A.SALIDA = os.path.join(A.AQUI, '1_3')
S = {}                                  # nombre -> imagen


# ===================== utiles =====================

def ruido(celdas_x, celdas_y, semilla, w=W, h=H):
    """Ruido suave entre 0 y 1 (valores al azar en una rejilla, interpolados)."""
    r = np.random.default_rng(semilla).random((celdas_y + 2, celdas_x + 2))
    y, x = np.mgrid[0:h, 0:w]
    fx, fy = x / w * celdas_x, y / h * celdas_y
    ix, iy = fx.astype(int), fy.astype(int)
    tx, ty = fx - ix, fy - iy
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    return (r[iy, ix] * (1 - tx) + r[iy, ix + 1] * tx) * (1 - ty) + (r[iy + 1, ix] * (1 - tx) + r[iy + 1, ix + 1] * tx) * ty


def bayer(w=W, h=H):
    y, x = np.mgrid[0:h, 0:w]
    return (BAYER[(y & 3) * 4 + (x & 3)] + .5) / 16


def rgba(a, m):
    return Image.fromarray(np.dstack([a, m.astype(np.uint8) * 255]), 'RGBA')


def sprite(nombre, a, m):
    S[nombre] = A.sprite(nombre, a, m)
    return S[nombre]


def fondo(nombre, a):
    S[nombre] = A.fondo(nombre, a)
    return S[nombre]


def entero(nombre, a, m):               # sprite de pantalla completa (320 x 180), sin recortar
    S[nombre] = A.guardar('sprites', nombre, rgba(a, m))
    A.POS.append((nombre, W, H, 0, H))
    return S[nombre]


# --- dibujo con giro y escala alrededor de un punto: asi cuelgan y se balancean las piezas ---
class Giro:
    px, py, ang, s, tinte = 160, 0, 0.0, 1.0, None


T = Giro()


def poner(px, py, ang=0, s=1.0, tinte=None):
    T.px, T.py, T.ang, T.s, T.tinte = px, py, math.radians(ang), s, tinte


def tp(pts):
    c, sn = math.cos(T.ang), math.sin(T.ang)
    return [[T.px + (x * c + y * sn) * T.s, T.py + (-x * sn + y * c) * T.s] for x, y in pts]


def TP(pts, c):
    P(tp(pts), T.tinte or c)


def TE(cx, cy, rx, ry, c, n=18):
    TP([(cx + rx * math.cos(i * 2 * math.pi / n), cy + ry * math.sin(i * 2 * math.pi / n)) for i in range(n)], c)


def TS(pts, ancho, c):                  # trazo con grosor, en unidades de la pieza
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d = math.hypot(x1 - x0, y1 - y0) or 1
        nx, ny = -(y1 - y0) / d * ancho / 2, (x1 - x0) / d * ancho / 2
        TP([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)], c)


# ===================== colores =====================
CARNE, CARNE_O, CARNE_N, CARNE_L, BRILLO = '#b02c2a', '#74191d', '#4a1016', '#d04a3c', '#f0cfb0'
GRASA, GRASA_O, HUESO, HUESO_O, HIERRO = '#f1e2b8', '#dcbc84', '#f2f5e6', '#a8a3a6', '#76707a'
PIEL, PIEL_O, PIEL_L = '#e0b090', '#b98a72', '#f0cfb0'
CAMISON, CAMISON_O = '#e4e2d6', '#a9b1ac'
MANCHA, MANCHA_O, MANCHA_L = '#8a1c20', '#4a1016', '#d04a3c'


# ===================== el bosque =====================

def cielo_noche():
    R(0, 0, W, H, '#16223a')
    for y, c in ((0, '#0a0e1a'), (22, '#0e1524'), (48, '#121c30')):
        R(0, y, W, 26, c)


def tronco(x, w, c, base=H, raiz=True):
    P([[x - w / 2, 0], [x + w / 2, 0], [x + w / 2 + (2 if raiz else 0), base], [x - w / 2 - (2 if raiz else 0), base]], c)


def nieve():
    P([[0, 112], [60, 108], [130, 111], [200, 107], [270, 110], [320, 108], [320, 180], [0, 180]], '#8c8a96')
    P([[0, 128], [80, 122], [150, 126], [240, 121], [320, 125], [320, 180], [0, 180]], '#a09ea8')
    P([[0, 150], [100, 143], [200, 147], [320, 141], [320, 180], [0, 180]], '#b6b4bc')
    # el camino: apenas una hondonada, con huellas que ya estaban
    P([[153, 110], [167, 110], [196, 150], [124, 150]], '#84828e'); P([[124, 150], [196, 150], [220, 180], [100, 180]], '#a6a4ae')
    for i, (x, y) in enumerate(((158, 116), (164, 123), (154, 132), (168, 143))):
        E(x, y, 2 + i * .7, 1 + i * .35, '#5c5a6c')


def bosque(hueco=False, cerrado=0):
    """hueco: deja el centro libre para el arbol partido. cerrado 0..2: los troncos tapan el camino."""
    cielo_noche()
    lejos = (8, 30, 47, 66, 88, 104, 126, 140, 181, 197, 214, 236, 252, 271, 296, 312)
    for i, x in enumerate(lejos):
        if hueco and 118 < x < 204:
            continue
        tronco(x, 5 + i % 3 * 2, '#1c2a44', 112 + i % 2, False)
    nieve()
    medio = ((20, 13), (76, 10), (118, 12), (205, 11), (246, 14), (300, 12))
    for x, w in medio:
        if hueco and 100 < x < 220:
            continue
        tronco(x, w, '#101828', 128 + w % 5)
        R(x - w // 2 - 3, 127 + w % 5, w + 6, 2, '#b6b4bc')     # la nieve al pie
    if cerrado:
        # mirar atras: donde estaba el camino hay troncos, cada vez mas juntos
        for x, w in (((134, 14), (188, 15)) if cerrado == 1 else ((112, 16), (139, 17), (163, 18), (186, 16), (211, 15))):
            tronco(x, w, '#0c1220', 150)
            R(x - w // 2 - 3, 149, w + 6, 2, '#b6b4bc')
    tronco(-4, 44, '#07090f', 180); tronco(318, 40, '#07090f', 180)
    if not hueco and not cerrado:
        tronco(58, 20, '#090c14', 168); tronco(262, 22, '#090c14', 172)
    # ramas negras que cruzan arriba
    for pts in ([[0, 20], [40, 12], [84, 18], [120, 8]], [[320, 30], [286, 16], [240, 22], [206, 10]], [[40, 12], [52, 0]], [[286, 16], [276, 2]]):
        for k in range(len(pts) - 1):
            x0, y0 = pts[k]; x1, y1 = pts[k + 1]
            P([[x0, y0 - 1], [x1, y1 - 1], [x1, y1 + 1], [x0, y0 + 2]], '#07090f')


def luz_bosque(x, y):                   # una luna que no se ve: frio, y casi nada
    l = lamp(x, y, 160, 66, 110) * .5
    s = np.clip((y - 104) / 70, 0, 1) * .16         # la nieve devuelve algo de luz
    a = .36
    return [a + l * .6 + s, a + l * .72 + s, a * 1.25 + l * 1.0 + s * 1.1]


def luz_arbol(x, y):                    # detras del arbol el cielo esta un poco mas claro: la silueta se recorta
    l = lamp(x, y, 160, 62, 84) * 1.15
    s = np.clip((y - 104) / 70, 0, 1) * .16
    a = .34
    return [a + l * .62 + s, a + l * .78 + s, a * 1.25 + l * 1.05 + s * 1.1]


def pies(paso):                         # los pies descalzos de ella, vistos desde arriba. paso 0 o 1: cual va delante
    for lado in (0, 1):
        d = 1 if lado == 0 else -1      # hacia donde cae el dedo gordo
        x = 160 - d * 30
        y = 134 if lado == paso else 148
        E(x, y + 8, 17, 9, '#7c7a88')                   # la nieve hundida alrededor
        P([[x - 10, 180], [x - 12, y + 20], [x - 12, y + 7], [x - 8, y + 1], [x + 8, y + 1], [x + 12, y + 7], [x + 12, y + 22], [x + 9, 180]], PIEL)
        P([[x - d * 12, y + 7], [x - d * 8, y + 1], [x - d * 5, y + 1], [x - d * 7, y + 22], [x - d * 6, 180], [x - d * 10, 180], [x - d * 12, y + 20]], PIEL_O)
        for i in range(5):              # los dedos: el gordo por dentro
            w = 6 if i == 0 else 4
            tx = x + d * (9 - i * 5) - w // 2
            h = 7 - i
            R(tx, y - h + i + 1, w, h + 1, PIEL)
            R(tx, y - h + i + 1, w, 2, PIEL_L)          # las unas
            R(tx + (w - 1 if d > 0 else 0), y - h + i + 3, 1, h - 2, PIEL_O)
        R(x - 5, y + 9, 10, 1, PIEL_O); R(x - 3, y + 15, 7, 1, PIEL_O)          # los tendones del empeine
        E(x - d * 13, y + 16, 3, 5, '#c8c6ce'); E(x + d * 2, y - 1 + (2 - paso), 4, 1, '#c8c6ce')      # nieve pegada


# El arbol partido: una Y abierta por un rayo. La mitad izquierda esta muerta y astillada;
# la derecha sigue viva. hojas: 2 (1.3), 1 (1.5), 0 (1.12).
def arbol(hojas=2):
    N = '#05070c'
    cx, base = 160, 150
    P([[cx - 34, base + 6], [cx - 20, base - 12], [cx + 20, base - 12], [cx + 34, base + 6], [cx + 12, base + 1], [cx - 12, base + 1]], N)
    # mitad muerta: se ha abierto y cae hacia la izquierda. Termina rota, sin una hoja
    P([[cx - 20, base - 10], [cx - 2, base - 10], [cx - 4, 118], [cx - 14, 96], [cx - 34, 72], [cx - 58, 52], [cx - 84, 40], [cx - 92, 30], [cx - 96, 42],
       [cx - 80, 54], [cx - 58, 68], [cx - 40, 88], [cx - 30, 108], [cx - 24, 126]], N)
    P([[cx - 92, 30], [cx - 106, 25], [cx - 98, 37]], N); P([[cx - 84, 40], [cx - 91, 19], [cx - 80, 36]], N)
    P([[cx - 58, 54], [cx - 66, 30], [cx - 73, 10], [cx - 68, 10], [cx - 60, 30], [cx - 51, 50]], N)
    P([[cx - 66, 31], [cx - 82, 23], [cx - 80, 19], [cx - 64, 26]], N); P([[cx - 73, 10], [cx - 77, 2], [cx - 70, 9]], N)
    P([[cx - 40, 76], [cx - 45, 54], [cx - 41, 38], [cx - 38, 54], [cx - 35, 72]], N)
    P([[cx - 43, 52], [cx - 52, 44], [cx - 42, 47]], N)
    # mitad viva: sigue en pie
    P([[cx + 2, base - 10], [cx + 20, base - 10], [cx + 22, 120], [cx + 25, 96], [cx + 31, 70], [cx + 41, 44], [cx + 49, 18], [cx + 42, 16], [cx + 33, 42],
       [cx + 21, 68], [cx + 11, 92], [cx + 4, 116]], N)
    P([[cx + 31, 70], [cx + 54, 58], [cx + 74, 40], [cx + 78, 44], [cx + 58, 64], [cx + 34, 78]], N)
    P([[cx + 41, 44], [cx + 28, 30], [cx + 22, 12], [cx + 27, 12], [cx + 34, 28], [cx + 45, 38]], N)
    P([[cx + 49, 18], [cx + 62, 5], [cx + 66, 8], [cx + 53, 22]], N)
    P([[cx + 56, 60], [cx + 84, 62], [cx + 84, 66], [cx + 56, 66]], N)
    # la herida: la madera clara de las dos caras por donde se abrio, y las astillas en medio
    P([[cx - 2, base - 10], [cx - 4, 118], [cx - 14, 96], [cx - 34, 72], [cx - 58, 52], [cx - 57, 59], [cx - 33, 79], [cx - 13, 102], [cx - 8, 120], [cx - 7, base - 10]], '#a09ea8')
    P([[cx - 14, 96], [cx - 34, 72], [cx - 58, 52], [cx - 57, 55], [cx - 33, 75], [cx - 13, 99]], '#c8c6ce')
    P([[cx + 2, base - 10], [cx + 4, 116], [cx + 11, 92], [cx + 21, 68], [cx + 24, 71], [cx + 14, 95], [cx + 8, 118], [cx + 7, base - 10]], '#7c7a88')
    P([[cx - 5, base - 10], [cx - 2, 122], [cx, base - 10]], '#c8c6ce'); P([[cx + 1, base - 10], [cx + 3, 128], [cx + 5, base - 10]], '#a09ea8')
    R(cx - 26, base - 13, 10, 1, '#b6b4bc'); R(cx + 58, 59, 14, 1, '#b6b4bc'); R(cx - 80, 39, 8, 1, '#b6b4bc')     # nieve
    # hojas: solo en el lado vivo. Verde, el unico color del bosque.
    copas = [(cx + 26, 8, 15, 9), (cx + 64, 3, 13, 8), (cx + 78, 36, 14, 9), (cx + 50, 22, 15, 9), (cx + 88, 60, 11, 7), (cx + 44, 0, 12, 6), (cx + 12, 22, 9, 6)]
    quedan = {2: 7, 1: 2, 0: 0}[hojas]
    for i, (x, y, rx, ry) in enumerate(copas[:quedan]):
        E(x, y, rx, ry, '#2c4420'); E(x - 3, y - 2, rx * .6, ry * .55, '#4c6c2c'); R(int(x - rx * .5), int(y - ry * .5), 3, 1, '#8ca84c')
    if hojas == 1:                      # y dos hojas que caen
        R(cx + 70, 86, 2, 1, '#4c6c2c'); R(cx + 52, 118, 2, 1, '#4c6c2c')
    if hojas == 0:                      # ninguna: quedan las ramitas
        for x, y in ((cx + 26, 8), (cx + 64, 3), (cx + 78, 36)):
            linea([[x - 6, y + 4], [x, y], [x + 5, y - 4]], N); linea([[x, y], [x + 6, y + 2]], N)


# ===================== el granero =====================

def fachada():
    R(0, 0, W, H, '#5a1a1c')
    for x in range(0, W, 16):           # tablas
        R(x, 0, 1, 156, '#2a0a0e'); R(x + 1, 0, 2, 156, '#74191d' if (x // 16) % 3 == 0 else '#63191c')
        R(x + 6 + (x // 16) % 5, 30 + (x * 7) % 90, 2, 3, '#2a0a0e')            # nudos
    R(0, 0, W, 10, '#1a0608'); R(0, 10, W, 3, '#2a0a0e')                        # el alero
    # la nieve contra la pared
    P([[0, 156], [70, 152], [106, 156], [214, 156], [250, 152], [320, 155], [320, 180], [0, 180]], '#a09ea8')
    P([[0, 168], [120, 163], [200, 164], [320, 167], [320, 180], [0, 180]], '#b6b4bc')
    # marco y hueco
    R(100, 22, 120, 136, '#1a0608'); R(106, 28, 108, 130, '#0a0406')


def hojas_granero():                    # la puerta del granero: dos hojas de tablas con su travesano
    for x0 in (106, 161):
        R(x0, 28, 53, 126, '#4a1016')
        for x in range(x0 + 1, x0 + 53, 9):
            R(x, 28, 1, 126, '#1a0608'); R(x + 1, 28, 2, 126, '#63191c')
        R(x0, 40, 53, 6, '#34100f'); R(x0, 132, 53, 6, '#34100f')
        d = 1 if x0 == 106 else -1
        P([[x0 + (2 if d > 0 else 51), 46], [x0 + (8 if d > 0 else 45), 46], [x0 + (51 if d > 0 else 2), 132], [x0 + (45 if d > 0 else 8), 132]], '#34100f')
        R(x0 + (2 if d > 0 else 43), 34, 8, 3, HIERRO); R(x0 + (2 if d > 0 else 43), 142, 8, 3, HIERRO)    # bisagras
    R(159, 28, 2, 126, '#0a0406')
    R(150, 88, 5, 9, HIERRO); R(151, 90, 3, 5, '#2a0a0e')                       # la argolla


def hoja_cocina():                      # 1.5: en el hueco esta la puerta de su cocina, con su tirador
    R(106, 28, 108, 126, '#5a4032'); R(112, 34, 96, 120, '#a8937c')
    P([[122, 44], [198, 44], [198, 86], [122, 86]], '#8d775f'); P([[122, 96], [198, 96], [198, 144], [122, 144]], '#8d775f')
    R(122, 44, 76, 1, '#6b5846'); R(122, 96, 76, 1, '#6b5846')
    R(116, 88, 6, 8, '#e3c98a'); R(117, 90, 3, 4, '#8a6a4a')


def rendija():                          # la luz roja que sale por debajo
    R(104, 154, 112, 3, '#ff9070')
    P([[104, 157], [216, 157], [236, 180], [84, 180]], '#e06a5a')


def luz_fachada(x, y):
    r = lamp(x, y, 160, 160, 46) * 1.5                  # la rendija
    a = .3
    return [a + r * 1.5, a * 1.05 + r * .42, a * 1.3 + r * .36]


def dentro_fondo():
    vx, vy = 160, 78
    R(0, 0, W, H, '#34100f')
    R(vx - 26, vy - 22, 52, 44, '#c84038'); R(vx - 18, vy - 16, 36, 34, '#f07860')      # el fondo arde
    P([[0, 0], [W, 0], [vx + 26, vy - 22], [vx - 26, vy - 22]], '#2a0a0e')
    P([[0, 0], [vx - 26, vy - 22], [vx - 26, vy + 22], [0, H]], '#4a1016')
    P([[W, 0], [vx + 26, vy - 22], [vx + 26, vy + 22], [W, H]], '#4a1016')
    P([[0, H], [vx - 26, vy + 22], [vx + 26, vy + 22], [W, H]], '#3a0e10')
    for f in (.0, .22, .42, .6, .76, .9):       # las costillas del granero: un marco de vigas a cada tramo
        xl, xr = (vx - 26) * f, W - (W - vx - 26) * f
        yt, yb = (vy - 22) * f, H - (H - vy - 22) * f
        g = max(1, int(5 * (1 - f)))
        R(xl, yt, g, yb - yt, '#1a0608'); R(xr - g, yt, g, yb - yt, '#1a0608'); R(xl, yt, xr - xl, g, '#1a0608')
    for i in range(1, 6):               # juntas del suelo
        linea([[vx - 26 + i * 52 / 6, vy + 22], [i * W / 6, H]], '#2a0a0e')
    for carril in (-1, 0, 1):           # los tres rieles
        P([[160 + carril * 104 - 3, 0], [160 + carril * 104 + 3, 0], [vx + carril * 17 + 1, vy - 22], [vx + carril * 17 - 1, vy - 22]], '#0a0406')
    # las que esperan: tres filas que se pierden hacia el fondo
    cuelgan = [(-1, .18, 2), (1, .26, 5), (-1, .44, 4), (1, .5, 1), (0, .56, 3), (-1, .64, 5), (1, .7, 2), (0, .76, 1), (-1, .82, 3), (1, .86, 4), (0, .9, 2)]
    for carril, f, cual in cuelgan:
        s = .62 * (1 - f) + .03
        poner(vx + carril * (17 + 87 * (1 - f)), (vy - 22) * f + 1, 0, s, '#12040a' if f < .5 else '#200809')
        PIEZAS[cual - 1]()
    T.tinte = None
    E(214, 166, 20, 4, '#1a0608'); E(210, 165, 8, 1, '#74191d')         # el charco del goteo


def luz_dentro(x, y):
    f = lamp(x, y, 160, 82, 60) * 1.5
    a = .34
    return [a * 1.5 + f * 1.3, a * .8 + f * .5, a * .8 + f * .42]


def vaho(semilla, densidad):            # el aliento del granero: una nube rota, a medio ver
    n = ruido(7, 4, semilla) * .65 + ruido(16, 9, semilla + 50) * .35
    y, x = np.mgrid[0:H, 0:W]
    n = n * np.clip(1.15 - np.abs(y - 118) / 90, 0, 1)
    m = (n - .46) * 2.2 * densidad > bayer()
    a = np.zeros((H, W, 3), np.uint8)
    a[:] = hexc('#5b3a35'); a[n > .64] = hexc('#8a5a4c')
    return a, m


# ===================== las cinco piezas =====================
# Se dibujan colgadas de su gancho, en (0,0), y hacia abajo. Carne de animal: cortes de carniceria.

def gancho(largo=8):
    TS([(0, -30), (0, largo - 4)], 1.6, HIERRO)
    TS([(0, largo - 4), (3, largo), (0, largo + 4), (-3, largo + 1)], 1.6, '#a8a3a6')


def pieza_costillar():
    gancho()
    TP([(-8, 8), (14, 8), (33, 22), (40, 60), (37, 104), (27, 130), (6, 138), (-18, 132), (-30, 112), (-35, 84), (-34, 48), (-25, 22)], CARNE)
    for i in range(7):                  # las costillas se marcan bajo la carne: un lomo claro y un surco
        y = 40 + i * 13
        TS([(-33, y + 4), (-8, y), (18, y - 3), (37, y - 1)], 5.5, CARNE_L)
        TS([(-33, y + 8), (-8, y + 4), (18, y + 1), (37, y + 3)], 1.6, CARNE_O)
        TP([(-37, y + 1), (-31, y), (-30, y + 6), (-37, y + 7)], HUESO)     # el hueso, donde lo serraron
        TE(-34, y + 4, 1.2, 1.4, HUESO_O)
    TP([(18, 30), (33, 22), (40, 60), (37, 104), (27, 130), (16, 135), (26, 104), (29, 62), (25, 34)], CARNE_O)       # el lado que no ve la luz
    TP([(-25, 22), (-8, 8), (14, 8), (33, 22), (34, 31), (-29, 34)], GRASA)       # la capa de grasa, arriba
    TP([(-29, 34), (34, 31), (34, 34), (-30, 37)], GRASA_O)
    TS([(-18, 16), (8, 14)], 1.2, HUESO)
    TS([(-20, 46), (-18, 120)], 1.6, BRILLO); TS([(-10, 60), (-9, 76)], 1, BRILLO)      # mojado
    TS([(6, 138), (6, 147)], 1.2, CARNE_O); TE(6, 149, 1.5, 2, CARNE_O)                 # una gota a punto de caer


def pieza_pierna():
    gancho(4)
    TS([(0, 2), (0, 32)], 6, HUESO); TE(0, 5, 5, 4, HUESO); TS([(2, 6), (2, 30)], 2, HUESO_O)
    TP([(-5, 26), (5, 26), (10, 46), (20, 66), (30, 92), (28, 120), (14, 138), (-8, 142), (-26, 128), (-32, 100), (-22, 68), (-10, 46)], CARNE)
    TP([(10, 46), (20, 66), (30, 92), (28, 120), (14, 138), (5, 141), (17, 116), (19, 92), (10, 66), (4, 46)], CARNE_O)
    TP([(-10, 46), (-22, 68), (-32, 100), (-26, 128), (-15, 136), (-23, 104), (-14, 72), (-5, 48)], GRASA)          # la capa de grasa
    TP([(-14, 72), (-23, 104), (-15, 136), (-12, 132), (-19, 104), (-11, 74)], GRASA_O)
    TS([(-2, 56), (4, 92), (0, 126)], 1.2, CARNE_O)                 # la costura entre musculos
    TS([(-9, 76), (-11, 112)], 3.5, CARNE_L); TS([(-10, 84), (-11, 98)], 1.2, BRILLO)
    TE(3, 136, 12, 5, CARNE_L); TE(3, 136, 3.5, 2, HUESO)           # el corte, abajo
    TS([(12, 140), (12, 147)], 1.2, CARNE_O)


def pieza_falda(detalle=False):
    for x in (-18, 18):                 # pesa: cuelga de dos ganchos
        TS([(x, -30), (x, 6)], 1.6, HIERRO); TS([(x, 6), (x + 3, 10), (x, 14)], 1.6, '#a8a3a6')
    TP([(-30, 8), (30, 6), (36, 40), (34, 96), (28, 134), (-4, 142), (-32, 132), (-38, 90), (-36, 40)], CARNE)
    TP([(10, 96), (34, 90), (28, 134), (-4, 142), (-20, 137), (6, 122)], CARNE_O)
    # vetas de grasa que cruzan la pieza
    for k, (y0, y1, g) in enumerate(((34, 28, 9), (62, 55, 4), (88, 80, 7), (112, 108, 3))):
        TP([(-37, y0), (-10, y0 - 3), (14, y1 + 2), (35, y1), (35, y1 + g), (14, y1 + 2 + g), (-10, y0 - 3 + g), (-37, y0 + g)], GRASA)
        TS([(-37, y0 + g), (-10, y0 - 3 + g), (14, y1 + 2 + g), (35, y1 + g)], 1.2, GRASA_O)
    for x, y in ((-24, 48), (-4, 46), (18, 44), (-18, 74), (6, 72), (24, 70), (-10, 100), (10, 100)):
        TS([(x, y), (x + 6, y + 3)], 1, GRASA)                       # el veteado
    TS([(-34, 44), (-36, 88), (-31, 128)], 2.5, CARNE_L); TS([(-33, 56), (-34, 70)], 1.2, BRILLO)
    TS([(-22, 16), (-8, 14)], 1.2, BRILLO)
    if detalle:                         # de cerca: las fibras, y lo mojado
        g = np.random.default_rng(8)
        for i in range(90):             # fibras cortas, cada una a su aire
            x, y, l = g.uniform(-36, 36), g.uniform(26, 70), g.uniform(3, 9)
            TS([(x, y), (x + g.uniform(-.6, .6), y + l)], .28, CARNE_O if i % 4 else CARNE_L)
        TS([(-40, 57), (-22, 54.5), (-6, 56), (10, 58.5), (26, 56), (40, 54.5)], 1.1, CARNE_N)      # una costura honda
        for x, y, r in ((-18, 40.5, 1.1), (4, 47, .9), (17, 39.5, 1.3), (-6, 52, .8), (-24, 50, .7), (11, 58, .8)):
            TE(x, y, r * 1.5, r * .55, BRILLO)                       # gotas de luz en la grasa
        TS([(-30, 33), (-8, 30), (12, 35), (30, 31)], .5, HUESO)


def pieza_canal():                      # media res: la mas grande. No cabe en pantalla
    TS([(0, -30), (0, 2)], 2.2, HIERRO); TS([(0, 2), (4, 7), (0, 12), (-4, 8)], 2.2, '#a8a3a6')
    TS([(0, 6), (0, 26)], 7, HUESO)                                  # la pata, por donde cuelga
    TP([(-8, 18), (8, 18), (14, 36), (30, 56), (40, 90), (43, 140), (38, 196), (-32, 196), (-41, 150), (-43, 100), (-34, 60), (-16, 36)], CARNE)
    TP([(-30, 66), (24, 62), (33, 98), (34, 196), (-30, 196), (-36, 110)], CARNE_N)          # por dentro: el hueco
    for i in range(9):                  # el costillar, visto por dentro
        y = 76 + i * 14
        TS([(-35, y + 3), (-12, y - 2), (12, y - 4), (32, y - 1)], 4, CARNE_O)
        TS([(-35, y + 3), (-12, y - 2), (12, y - 4), (32, y - 1)], 1.6, GRASA)
    for y in range(60, 196, 9):         # el espinazo, a la izquierda
        TE(-39, y, 4, 3.6, HUESO); TE(-38, y + 1, 2, 1.6, HUESO_O)
    TP([(30, 56), (40, 90), (43, 140), (38, 196), (34, 196), (38, 140), (35, 92), (26, 60)], GRASA)
    TE(4, 52, 13, 8, GRASA); TE(7, 54, 8, 4, GRASA_O)                # la grasa del rinon
    TS([(-10, 30), (-22, 52), (-32, 64)], 3, CARNE_L); TS([(-14, 38), (-21, 50)], 1.2, BRILLO)
    TS([(41, 100), (42, 150)], 1.2, BRILLO)


def pieza_paletilla():                  # cuelga mas abajo, de una cadena
    for y in range(-30, 30, 5):
        TE(0, y, 1.6, 2.4, HIERRO)
    TS([(0, 28), (4, 33), (0, 38)], 1.6, '#a8a3a6')
    TS([(8, 118), (10, 156)], 5.5, HUESO); TE(10, 158, 5, 4, HUESO); TS([(10.5, 120), (12.5, 154)], 1.6, HUESO_O)      # el codillo
    TP([(-6, 34), (8, 32), (25, 44), (35, 66), (32, 92), (20, 112), (12, 132), (2, 130), (-4, 114), (-22, 104), (-33, 80), (-29, 56), (-17, 42)], CARNE)
    TP([(25, 44), (35, 66), (32, 92), (20, 112), (12, 132), (7, 131), (14, 108), (24, 88), (26, 66), (18, 48)], CARNE_O)
    TP([(-4, 40), (12, 42), (16, 70), (6, 74), (-6, 62)], HUESO); TP([(10, 42), (12, 42), (16, 70), (6, 74), (12, 66)], HUESO_O)    # la pala
    TP([(-29, 56), (-17, 42), (-12, 46), (-22, 60), (-25, 82), (-18, 100), (-22, 104), (-33, 80)], GRASA)
    TP([(-25, 82), (-18, 100), (-22, 104), (-29, 90)], GRASA_O)
    TS([(-8, 70), (-4, 96), (4, 112)], 1.2, CARNE_O)
    TS([(-16, 64), (-17, 90)], 2.5, CARNE_L); TS([(-15, 70), (-16, 80)], 1.2, BRILLO)
    TS([(0, 130), (0, 138)], 1.2, CARNE_O)


PIEZAS = [pieza_costillar, pieza_pierna, pieza_falda, pieza_canal, pieza_paletilla]
NOMBRES = ['costillar', 'pierna', 'falda', 'media_canal', 'paletilla']
GANCHO_X = [186, 198, 190, 176, 188]    # donde cuelga cada una


def luz_pieza(x, y):                    # la luz del fondo les da por un lado, y lo mojado brilla
    l = lamp(x, y, 96, 70, 90) * .85
    a = .42
    return [a * 1.25 + l * 1.05, a + l * .82, a + l * .76]


def luz_cerca(x, y):                    # la que roza la cara: casi sin luz, solo un borde
    l = lamp(x, y, 60, 40, 80) * 1.0
    a = .3
    return [a * 1.3 + l * 1.05, a + l * .7, a + l * .64]


# La mano de ella, desde abajo a la derecha, apartando. mancha 0..4: limpia, dedos, mano, muneca, antebrazo.
def mano(mancha):
    # antebrazo
    P([[318, 180], [282, 180], [236, 124], [250, 110], [320, 150]], PIEL)
    P([[318, 180], [300, 180], [246, 118], [250, 110], [320, 150]], PIEL_O)
    # dorso
    P([[236, 124], [222, 104], [224, 86], [238, 78], [254, 86], [258, 104], [250, 114]], PIEL)
    P([[250, 114], [258, 104], [254, 86], [248, 84], [250, 100], [244, 116]], PIEL_O)
    # dedos, hacia arriba y a la izquierda
    dedos = (([222, 104], [208, 80], 5), ([226, 90], [216, 62], 5.5), ([234, 82], [230, 54], 5.5), ([244, 80], [245, 58], 5))
    for (x0, y0), (x1, y1), g in dedos:
        P([[x0 - g / 2, y0], [x1 - g / 2 + 1, y1], [x1 + g / 2 - 1, y1 - 1], [x0 + g / 2, y0 - 2]], PIEL)
        P([[x0 + g / 2 - 2, y0 - 1], [x1 + g / 2 - 2, y1], [x1 + g / 2 - 1, y1 - 1], [x0 + g / 2, y0 - 2]], PIEL_O)
        E((x0 + x1) / 2, (y0 + y1) / 2 - 1, g / 2 - .5, 1, PIEL_O)                # el nudillo
        R(x1 - 1, y1 - 1, 3, 2, PIEL_L)                                           # la una
    P([[254, 96], [266, 84], [270, 70], [264, 68], [258, 80], [252, 86]], PIEL)   # pulgar
    if mancha >= 1:                     # las yemas
        for (x0, y0), (x1, y1), g in dedos:
            fx, fy = x1 + (x0 - x1) * .38, y1 + (y0 - y1) * .38
            P([[fx - g / 2, fy], [x1 - g / 2 + 1, y1], [x1 + g / 2 - 1, y1 - 1], [fx + g / 2, fy - 1]], MANCHA)
    if mancha >= 2:                     # los dedos enteros y medio dorso
        for (x0, y0), (x1, y1), g in dedos:
            P([[x0 - g / 2, y0], [x1 - g / 2 + 1, y1], [x1 + g / 2 - 1, y1 - 1], [x0 + g / 2, y0 - 2]], MANCHA)
            R(x1, y1 + 4, 1, 5, MANCHA_L)
        P([[222, 104], [224, 86], [238, 78], [254, 86], [250, 96], [238, 92], [230, 104]], MANCHA)
        P([[264, 68], [270, 70], [267, 80], [260, 78]], MANCHA)
    if mancha >= 3:                     # hasta la muneca, y un hilo que baja
        P([[236, 124], [222, 104], [224, 86], [238, 78], [254, 86], [258, 104], [250, 114]], MANCHA)
        P([[250, 114], [258, 104], [254, 86], [248, 84], [250, 100], [244, 116]], MANCHA_O)
        P([[254, 96], [266, 84], [270, 70], [264, 68], [258, 80], [252, 86]], MANCHA)
        P([[240, 122], [246, 118], [262, 140], [258, 146]], MANCHA)
        R(232, 92, 2, 7, MANCHA_L); R(242, 88, 1, 5, BRILLO)
    if mancha >= 4:                     # el antebrazo
        P([[282, 180], [236, 124], [250, 110], [300, 140], [296, 152], [306, 170], [300, 180]], MANCHA)
        P([[300, 180], [262, 138], [268, 134], [306, 170]], MANCHA_O)
        P([[300, 140], [320, 152], [320, 160], [304, 152]], MANCHA)
        R(262, 132, 2, 9, MANCHA_L); R(276, 150, 1, 6, BRILLO)


# ===================== el claro =====================

def persona(x, y, s, ropa, ropa_o, pelo, brazo=0, nino=False):
    """Sentada en la hierba, de espaldas. y = suelo. brazo 1: el codo sube, se lleva algo a la boca."""
    a = 26 * s if not nino else 17 * s          # alto del tronco
    w = 11 * s if not nino else 8 * s
    P([[x - w, y], [x - w * .8, y - a], [x + w * .8, y - a], [x + w, y]], ropa)
    P([[x + w * .2, y], [x + w * .3, y - a], [x + w * .8, y - a], [x + w, y]], ropa_o)
    P([[x - w * 1.5, y + 1], [x + w * 1.5, y + 1], [x + w * 1.2, y - 5 * s], [x - w * 1.2, y - 5 * s]], ropa_o)      # las piernas, recogidas
    R(x - 2 * s, y - a - 3 * s, 4 * s, 4 * s, '#dcaa8a')                                                          # la nuca
    E(x, y - a - 8 * s, 5.5 * s, 6 * s, pelo)
    if brazo:
        P([[x + w * .7, y - a + 3 * s], [x + w * 1.7, y - a * .55], [x + w * .9, y - a - 4 * s], [x + w * .5, y - a - 2 * s], [x + w * 1.1, y - a * .6]], ropa)
    else:
        P([[x - w * .9, y - a + 3 * s], [x - w * 1.5, y - 4 * s], [x - w * 1.1, y - 3 * s], [x - w * .6, y - a * .5]], ropa)


def mantel(x, y, w, h):
    for j in range(h // 4):
        for i in range(w // 6):
            dx = (h // 4 - j) * 2
            R(x + i * 6 - dx + j * 2, y + j * 4, 6, 4, '#f2f5e6' if (i + j) % 2 else '#d8443c')


def claro():
    # cielo
    R(0, 0, W, 80, '#7cb8e0')
    for y, c in ((30, '#98cce8'), (50, '#bce0f0'), (64, '#dcf0f4')):
        R(0, y, W, 20, c)
    E(246, 22, 11, 11, '#fffbe0')
    for x, y, r in ((60, 26, 16), (82, 30, 22), (110, 28, 14), (180, 40, 12), (198, 44, 17)):
        E(x, y, r, r * .32, '#ffffff')
    # colinas y arboles redondos
    P([[0, 78], [60, 62], [130, 72], [210, 58], [280, 68], [320, 60], [320, 96], [0, 96]], '#6ca860')
    for x, y, r, c in ((24, 62, 26, '#2f7a34'), (70, 70, 18, '#3c9040'), (118, 66, 22, '#2f7a34'), (226, 62, 24, '#3c9040'), (290, 58, 30, '#2f7a34'), (170, 72, 14, '#3c9040')):
        R(x - 2, y, 4, 24, '#6b452c')
        E(x, y - 4, r, r * .8, c); E(x - r * .25, y - 4 - r * .25, r * .6, r * .5, '#5cb848'); E(x - r * .4, y - 4 - r * .4, r * .25, r * .2, '#a8e060')
    # la hierba
    R(0, 86, W, 94, '#5cb848')
    P([[0, 104], [320, 98], [320, 180], [0, 180]], '#70cc50')
    P([[0, 136], [320, 128], [320, 180], [0, 180]], '#88dc58')
    for i in range(70):                 # flores
        x, y = (i * 53 + 17) % 320, 92 + (i * 37) % 86
        R(x, y, 2 if y > 130 else 1, 2 if y > 130 else 1, ('#ffffff', '#ffe060', '#ff8090', '#ffffff')[i % 4])
    for i in range(40):                 # matas
        x, y = (i * 71 + 40) % 320, 100 + (i * 29) % 78
        R(x, y, 1, 3, '#3c9040'); R(x + 2, y + 1, 1, 2, '#3c9040')
    # las familias, de espaldas, comiendo
    mantel(96, 112, 96, 20)
    R(120, 116, 12, 3, '#ffffff'); R(150, 120, 14, 4, '#ffffff'); R(153, 120, 8, 2, '#c03028'); R(124, 115, 5, 2, '#c03028'); R(172, 114, 8, 6, '#e8b040')
    persona(112, 136, 1.15, '#3070c8', '#2050a0', '#2c1a14', brazo=1)
    persona(146, 140, 1.25, '#f0c030', '#c89020', '#120d16')
    persona(170, 138, .9, '#e85088', '#b83868', '#2c1a14', brazo=1, nino=True)
    persona(194, 136, 1.1, '#f2f5e6', '#b8c4cc', '#482c1e', brazo=1)
    mantel(22, 100, 54, 12)
    persona(30, 108, .7, '#e86030', '#b84420', '#120d16', brazo=1); persona(50, 110, .75, '#40a8a0', '#2c7c78', '#2c1a14'); persona(66, 108, .55, '#f0c030', '#c89020', '#120d16', nino=True)
    mantel(244, 102, 48, 12)
    persona(254, 110, .75, '#8050b8', '#5c3890', '#120d16'); persona(276, 112, .8, '#f2f5e6', '#b8c4cc', '#2c1a14', brazo=1)
    # globo y cometa: demasiado
    E(206, 96, 4, 5, '#ff5060'); linea([[206, 101], [204, 120]], '#ffffff')
    # desde donde mira ella: hojas oscuras en los bordes
    for x, y, rx, ry in ((0, 20, 34, 40), (8, 90, 22, 50), (0, 170, 46, 20), (318, 14, 30, 34), (316, 100, 18, 56), (320, 176, 50, 16), (40, 0, 40, 9), (290, 0, 44, 8)):
        E(x, y, rx, ry, '#0c2414')
    for x, y, rx, ry in ((14, 40, 12, 8), (20, 112, 9, 12), (304, 46, 10, 8), (300, 124, 8, 14), (30, 170, 14, 6), (286, 172, 16, 5)):
        E(x, y, rx, ry, '#184020')


def luz_claro(x, y):                    # sol de anuncio
    l = lamp(x, y, 246, 22, 150) * .34
    return [1.0 + l, 1.0 + l * .95, .98 + l * .6]


# La paleta del juego no tiene estos colores: el claro usa la suya, mas viva. No pertenece al mismo mundo.
PAL_CLARO = np.array([hexc(h) for h in (
    '0c2414 184020 2f7a34 3c9040 5cb848 70cc50 88dc58 a8e060 6ca860 7cb8e0 98cce8 bce0f0 dcf0f4 ffffff fffbe0 ffe060 f0c030 c89020 '
    'e8b040 d8443c c03028 ff5060 ff8090 e85088 b83868 3070c8 2050a0 40a8a0 2c7c78 8050b8 5c3890 e86030 b84420 f2f5e6 b8c4cc dcaa8a '
    '6b452c 482c1e 2c1a14 120d16').split()])


# ===================== esconderse: las manos y el camison =====================

def escondite():
    R(0, 0, W, H, '#0c2414')
    P([[0, 0], [320, 0], [320, 26], [250, 34], [190, 28], [120, 36], [50, 30], [0, 36]], '#88dc58')        # el claro, arriba, lejos
    P([[0, 0], [320, 0], [320, 12], [0, 14]], '#bce0f0')
    for i in range(40):                 # las hojas que la tapan: un borde roto, no una fila
        x = (i * 37) % 330 - 6
        h = 10 + (i * 13) % 30
        rx = 7 + (i * 5) % 9
        E(x, 52 - h * .5, rx, h * .6, '#0c2414' if i % 3 else '#184020')
    R(0, 50, W, 130, '#0c2414')
    for i in range(46):
        x, y = (i * 67) % 320, 50 + (i * 41) % 130
        P([[x, y], [x + 8, y - 5], [x + 14, y + 2], [x + 5, y + 5]], '#184020' if i % 3 else '#143018')


def manos():                            # se mira: empapada entera. Ninguna herida: no es suya
    P([[40, 180], [58, 122], [100, 102], [160, 98], [220, 102], [262, 122], [280, 180]], CAMISON)       # el camison, sobre las rodillas
    P([[40, 180], [58, 122], [100, 102], [112, 102], [80, 128], [66, 180]], CAMISON_O)
    for x in (92, 228):
        R(x, 126, 1, 54, CAMISON_O)                                  # pliegues
    # lo empapado: baja por el centro y se abre. La tela se pega
    P([[118, 100], [160, 98], [204, 101], [222, 132], [214, 180], [104, 180], [100, 134]], MANCHA)
    P([[132, 108], [160, 104], [190, 108], [198, 150], [186, 180], [130, 180], [122, 146]], MANCHA_O)
    for x, y, h in ((102, 140, 26), (220, 136, 30), (112, 160, 20), (208, 158, 22)):
        R(x, y, 2, h, MANCHA)
    for x, y in ((84, 150), (238, 144), (76, 168), (246, 166), (90, 128), (232, 124)):
        R(x, y, 2, 2, MANCHA)                                        # salpicado en lo que queda blanco
    R(140, 126, 1, 30, MANCHA_L); R(176, 130, 1, 24, MANCHA_L); R(158, 140, 2, 12, BRILLO)
    for d in (-1, 1):                   # las dos manos, palmas arriba, sobre lo blanco
        cx = 160 + d * 70
        f = lambda pts: [[cx + d * x, y] for x, y in pts]
        P(f([(52, 180), (26, 180), (-6, 122), (14, 112), (36, 144)]), MANCHA)                 # antebrazo
        P(f([(52, 180), (42, 180), (8, 116), (14, 112), (36, 144)]), MANCHA_O)
        P(f([(-19, 120), (-17, 96), (-6, 88), (12, 90), (19, 104), (16, 120), (0, 127)]), MANCHA)          # palma
        P(f([(-12, 112), (-4, 104), (8, 108), (6, 118), (-6, 120)]), MANCHA_O)
        for k, (x0, x1, y1, g) in enumerate(((-14, -20, 66, 5), (-7, -9, 58, 5.5), (1, 2, 56, 5.5), (9, 12, 62, 5))):
            P(f([(x0 - g / 2, 96), (x1 - g / 2 + 1, y1), (x1 + g / 2 - 1, y1), (x0 + g / 2, 94)]), MANCHA)
            P(f([(x0 + g / 2 - 1.5, 95), (x1 + g / 2 - 2, y1 + 1), (x1 + g / 2 - 1, y1), (x0 + g / 2, 94)]), MANCHA_O)
            R(cx + d * x1 - 1, y1 + 3, 2, 2, PIEL_O)                 # una yema donde aun se ve la piel
            R(cx + d * x1 - 1, y1 + 12, 1, 6, MANCHA_L)
        P(f([(17, 106), (29, 92), (31, 78), (25, 76), (21, 90), (13, 98)]), MANCHA)           # pulgar
        R(cx - d * 4 - 1, 100, 3, 1, BRILLO); R(cx + d * 3, 110, 2, 1, MANCHA_L)
        for k, x in enumerate((-12, 2, 14)):
            R(cx + d * x, 128 + k * 4, 1, 6 + k * 3, MANCHA)        # gotea sobre el camison


def luz_escondite(x, y):
    l = lamp(x, y, 160, 110, 100) * .7
    a = .42
    return [a + l, a + l * .96, a + l * .9]


# ===================== el charco =====================

def suelo_charco():
    R(0, 0, W, H, '#143018')
    n = ruido(14, 9, 31)
    for i in range(160):
        x, y = (i * 83) % 320, (i * 47) % 180
        R(x, y, 3 + i % 4, 1, '#184020' if n[y, x] > .5 else '#0c2414')
    for i in range(30):
        x, y = (i * 59 + 11) % 320, (i * 101) % 180
        P([[x, y], [x + 2, y - 7], [x + 4, y]], '#184020')


def charco(cara, fase, cerca=False):
    """El charco y lo que hay dentro. cara: False = vacio. La cara es un ovalo liso, sin un solo rasgo,
    y las ondas la parten en franjas que no casan."""
    cx, cy, rx, ry = 160, 96, 104, 52
    g = A.g
    E(cx, cy + 3, rx + 4, ry + 3, '#0a0406')                    # el borde mojado, que no es un ovalo limpio
    for t, r in ((20, 12), (75, 9), (140, 14), (200, 10), (250, 12), (310, 11), (345, 8)):
        E(cx + (rx + 1) * math.cos(math.radians(t)), cy + 3 + (ry + 1) * math.sin(math.radians(t)), r, r * .55, '#0a0406')
    E(cx + 118, cy + 30, 5, 2, '#0a0406'); E(cx - 120, cy - 22, 4, 2, '#0a0406')           # salpicaduras
    E(cx, cy, rx, ry, '#34100f')
    E(cx - 6, cy - 4, rx * .8, ry * .72, '#4a1016')
    E(cx - 14, cy - 10, rx * .5, ry * .4, '#5c1418')            # el cielo, que apenas se refleja
    dentro = g.m.copy() if g.rec else None
    if cara:
        k = 1.45 if cerca else 1.0
        fx, fy = cx + 4, cy + 2
        # el pelo, que cae a los lados, y el ovalo
        E(fx, fy - 4 * k, 21 * k, 26 * k, '#120d16')
        P([[fx - 21 * k, fy - 4 * k], [fx - 25 * k, fy + 30 * k], [fx - 12 * k, fy + 30 * k], [fx - 12 * k, fy]], '#120d16')
        P([[fx + 21 * k, fy - 4 * k], [fx + 25 * k, fy + 30 * k], [fx + 12 * k, fy + 30 * k], [fx + 12 * k, fy]], '#120d16')
        E(fx, fy, 13 * k, 18 * k, '#c08c78' if not cerca else '#d8a48c')
        R(fx - 5 * k, fy + 17 * k, 10 * k, 8 * k, '#c08c78' if not cerca else '#d8a48c')        # el cuello
        E(fx + 4 * k, fy + 2 * k, 7 * k, 13 * k, '#a47464')                                   # sombra a un lado: volumen, no rasgos
    # las ondas: cada franja se corre a un lado y algunas se pierden
    y0, y1 = cy - ry, cy + ry + 1
    a = g.a
    Y, X = np.mgrid[0:g.h, 0:g.w]
    en = ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 < .94
    copia = a.copy()
    for y in range(y0, y1):
        d = int(round(4.2 * math.sin(y * .55 + fase * 2.1) + 2.2 * math.sin(y * 1.3 + fase * 1.3)))
        fila = np.roll(copia[y], d, axis=0)
        rota = (y + int(fase * 2)) % 7 == 0 or (y * 3 + int(fase)) % 11 == 0
        if rota:
            fila = np.roll(copia[y], d + 9, axis=0) // 2 + np.array(hexc('#34100f')) // 2
        a[y][en[y]] = fila[en[y]]
    # anillos de la gota que acaba de caer
    for r in (.2, .46, .74):
        rr = r + fase * .05
        for t in range(0, 360, 2):
            if (t // 14 + int(fase)) % 3 == 0:
                continue
            x, y = cx - 10 + rx * rr * math.cos(math.radians(t)), cy - 4 + ry * rr * math.sin(math.radians(t))
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 < .9:
                R(x, y, 1, 1, '#a04048' if math.sin(math.radians(t)) < 0 else '#1a0608')
    R(cx - 44, cy - 26, 9, 1, '#c88080'); R(cx - 52, cy - 22, 4, 1, '#c88080')               # un brillo en el agua


def luz_charco(x, y):
    l = lamp(x, y, 150, 84, 110) * .5
    a = .5
    return [a + l, a + l * .95, a + l * .95]


# ===================== lo negro que se cierra =====================

def sombra(nivel):
    """Nivel 1..4. Una sombra que entra por los bordes: lobulos y dedos, nunca un rectangulo."""
    y, x = np.mgrid[0:H, 0:W]
    r = np.hypot((x - 160) / 205, (y - 92) / 122)                   # 0 en el centro, ~1 en las esquinas
    ang = np.arctan2(y - 92, x - 160)
    lob = .10 * np.sin(ang * 3 + nivel * 1.7) + .07 * np.sin(ang * 7 - nivel) + .04 * np.sin(ang * 13 + 2)
    n = (ruido(9, 5, 70 + nivel) - .5) * .34 + (ruido(22, 12, 90 + nivel) - .5) * .16
    lim = (1.02, .84, .66, .47)[nivel - 1]
    d = r + lob + n - lim                                           # > 0: sombra
    m = d * 9 + .5 > bayer()                                        # el borde se deshace en tramado
    a = np.zeros((H, W, 3), np.uint8)
    return a, m


# ===================== montar =====================

def render(base, luz, sp=26, extra=None, pal=None):
    if pal is not None:
        vieja, A.PAL = A.PAL, pal
    a, m = A.render(base, luz, sp, extra)
    if pal is not None:
        A.PAL = vieja
    return a, m


def maqueta(nombre, capas, texto, acotacion=None):
    im = Image.new('RGB', (320, 240), (0, 0, 0))
    for c in capas:
        c = S[c] if isinstance(c, str) else c
        if isinstance(c, tuple):
            sp = S[c[0]]; im.paste(sp, (c[1], c[2]), sp)
        elif c.size == (W, H):
            im.paste(c, (0, 0), c if c.mode == 'RGBA' else None)
        else:
            p = {q[0]: q for q in A.POS}[[k for k, v in S.items() if v is c][0]]
            im.paste(c, (p[3], p[4] - p[2]), c)
    if texto:
        A.frase(im, texto, 'ella', 188)
    if acotacion:
        d = ImageDraw.Draw(im); d.fontmode = '1'
        d.text((4, 2), acotacion, font=A.letra(), fill=(197, 164, 138))
    S['m_' + nombre] = A.guardar('maquetas', nombre, im)
    return im


def main():
    negro = lambda: R(0, 0, W, H, '#000000')

    # ---- bosque ----
    fondo('bosque', render(lambda: bosque(), luz_bosque)[0])
    fondo('bosque_arbol', render(lambda: bosque(hueco=True), luz_arbol)[0])
    fondo('troncos_1', render(lambda: bosque(cerrado=1), luz_bosque)[0])
    fondo('troncos_2', render(lambda: bosque(cerrado=2), luz_bosque)[0])
    for k in (0, 1):
        a, m = render(lambda: bosque(), luz_bosque, extra=lambda: pies(k))
        sprite('pies_%d' % (k + 1), a, m)
    for h in (2, 1, 0):
        a, m = render(lambda: bosque(hueco=True), luz_arbol, extra=lambda: arbol(h))
        sprite('arbol_hojas_%d' % h, a, m)

    # ---- granero por fuera ----
    fondo('granero', render(fachada, luz_fachada)[0])
    for nom, f in (('puerta_granero', hojas_granero), ('puerta_cocina', hoja_cocina), ('luz_bajo_puerta', rendija)):
        a, m = render(fachada, luz_fachada, extra=f)
        sprite(nom, a, m)

    # ---- dentro ----
    fondo('dentro', render(dentro_fondo, luz_dentro)[0])
    for k in (1, 2, 3):
        a, m = vaho(10 + k * 7, .8 + k * .1)
        entero('vaho_%d' % k, a, m)

    # ---- piezas: quieta, apartada y de vuelta ----
    for i, (f, nom) in enumerate(zip(PIEZAS, NOMBRES)):
        for suf, ang in (('', 0), ('_apartada', -24), ('_vuelve', 7)):
            def una():
                poner(GANCHO_X[i], 2, ang); f()
            a, m = render(negro, luz_pieza, extra=una)
            sprite('pieza_%d_%s%s' % (i + 1, nom, suf), a, m)

    def cerca():
        poner(150, -196, 3, 5.6); pieza_falda(detalle=True)
    fondo('pieza_3_en_la_cara', render(negro, luz_cerca, 30, extra=cerca)[0])

    for k in range(5):
        a, m = render(negro, luz_pieza, extra=lambda: mano(k))
        sprite('mano_%d' % k, a, m)

    # ---- claro ----
    fondo('claro', render(claro, luz_claro, 14, pal=PAL_CLARO)[0])

    # ---- manos ----
    pal_m = np.vstack([A.PAL, PAL_CLARO[:8]])
    fondo('escondite', render(escondite, luz_escondite, pal=pal_m)[0])
    a, m = render(escondite, luz_escondite, extra=manos, pal=pal_m)
    sprite('manos', a, m)

    # ---- charco ----
    fondo('suelo_charco', render(suelo_charco, luz_charco, pal=pal_m)[0])
    for nom, cara, cer in (('charco', True, False), ('charco_cerca', True, True), ('charco_vacio', False, False)):
        for k in (1, 2, 3):
            a, m = render(suelo_charco, luz_charco, extra=lambda: charco(cara, k, cer))
            sprite('%s_%d' % (nom, k), a, m)

    # ---- sombra ----
    for k in (1, 2, 3, 4):
        a, m = sombra(k)
        entero('sombra_%d' % k, a, m)

    # ---- maquetas de los catorce pasos ----
    pz = lambda i, suf='': 'pieza_%d_%s%s' % (i, NOMBRES[i - 1], suf)
    M = []
    M.append(maqueta('01_bosque', ['bosque', 'pies_1'], 'Hay un bosque. No hay nadie. Llevo la ropa de estar en casa.'))
    M.append(maqueta('02_arbol', ['bosque_arbol', 'arbol_hojas_2', 'pies_2'], 'Un árbol partido en dos. Sigue vivo por un lado.'))
    M.append(maqueta('03_troncos', ['troncos_2'], 'Quiero volver, pero el camino solo está delante.'))
    M.append(maqueta('04_puerta', ['granero', 'puerta_granero', 'luz_bajo_puerta'], 'Hay luz. Pienso que habrá alguien. Pienso que hará calor.'))
    M.append(maqueta('05_dentro', ['dentro', 'vaho_2'], 'Hace calor.'))
    M.append(maqueta('06_pieza_1', ['dentro', pz(1), 'vaho_1', 'mano_0'], 'Cuelgan del techo. Para pasar, tengo que tocarlas.'))
    M.append(maqueta('07_pieza_2', ['dentro', pz(2, '_apartada'), 'vaho_2', 'mano_1'], 'Están tibias.'))
    M.append(maqueta('08_pieza_3', ['pieza_3_en_la_cara'], 'Una me roza la cara. Se queda un poco pegada.'))
    M.append(maqueta('09_pieza_4', ['dentro', pz(4), 'vaho_3', 'mano_3'], 'Detrás de cada una hay otra.'))
    M.append(maqueta('10_pieza_5', ['dentro', pz(5, '_apartada'), 'vaho_1', 'mano_4'], 'Tengo algo en la boca. No recuerdo haberlo cogido.'))
    M.append(maqueta('11_claro', ['claro'], 'Hay gente comiendo. Se ríen. Huele muy bien.'))
    M.append(maqueta('12_manos', ['escondite', 'manos'], 'Me escondo. Estoy manchada entera y no es mía.'))
    M.append(maqueta('13_charco', ['suelo_charco', 'charco_1'], 'Hay una cara en el charco. La conozco. No la había visto nunca.'))
    M.append(maqueta('14_charco', ['suelo_charco', 'charco_3'], 'Sigo masticando.'))
    sm = [maqueta('sombra_%d' % k, ['bosque_arbol', 'arbol_hojas_2', 'pies_2', 'sombra_%d' % k], '') for k in (1, 2, 3, 4)]
    sm.append(maqueta('sombra_dentro', ['dentro', pz(4), 'vaho_2', 'sombra_3'], ''))
    sm.append(maqueta('sombra_claro', ['claro', 'sombra_2'], ''))

    # ---- hojas ----
    A.hoja('1_pasos_01_09', [('paso %d' % (i + 1), m) for i, m in enumerate(M[:9])], 3, 2, (320, 240))
    A.hoja('2_pasos_10_14', [('paso %d' % (i + 10), m) for i, m in enumerate(M[9:])] + [('la tercera, vuelve', maqueta('x_pieza_3', ['dentro', pz(3), 'vaho_1', 'mano_2'], ''))], 3, 2, (320, 240))
    A.hoja('3_piezas', [(('%d %s%s' % (i + 1, NOMBRES[i], suf)), S[pz(i + 1, suf)]) for suf in ('', '_apartada', '_vuelve') for i in range(5)], 5, 2, (130, 180), (40, 12, 14))
    A.hoja('4_manos', [('mano_%d' % k, S['mano_%d' % k]) for k in range(5)], 5, 3, (100, 126), (40, 12, 14))
    A.hoja('5_sombra', [('nivel %d' % (k + 1), m) for k, m in enumerate(sm[:4])] + [('dentro, nivel 3', sm[4]), ('claro, nivel 2', sm[5])], 3, 2, (320, 180))
    reuso = [('1.3: arbol', maqueta('r_arbol_2', ['bosque_arbol', 'arbol_hojas_2'], '')), ('1.5: menos hojas', maqueta('r_arbol_1', ['bosque_arbol', 'arbol_hojas_1'], '')),
             ('1.12: ninguna', maqueta('r_arbol_0', ['bosque_arbol', 'arbol_hojas_0'], '')),
             ('1.3: puerta', M[3]), ('1.5: la de la cocina', maqueta('r_puerta_cocina', ['granero', 'puerta_cocina', 'luz_bajo_puerta'], '')),
             ('1.5 y 1.12: las piezas giran', S['m_x_pieza_3'].crop((0, 0, 320, 180))),
             ('1.3: charco', M[12]), ('1.5: mas cerca', maqueta('r_charco_cerca', ['suelo_charco', 'charco_cerca_2'], '')),
             ('cuando se va', maqueta('r_charco_vacio', ['suelo_charco', 'charco_vacio_2'], ''))]
    A.hoja('6_se_repite', reuso, 3, 2, (320, 180))
    A.gif('charco', ['charco_1', 'charco_2', 'charco_3'], 260, '#143018')
    for i in range(5):
        A.gif('pieza_%d' % (i + 1), [pz(i + 1), pz(i + 1, '_apartada'), pz(i + 1), pz(i + 1, '_vuelve')], [700, 500, 250, 350], '#1a0608')

    with open(os.path.join(A.SALIDA, 'posiciones.txt'), 'w', encoding='utf-8') as f:
        f.write('nombre, ancho, alto, x, y (esquina inferior izquierda, como las pide AGS)\n')
        for p in A.POS:
            f.write('%s, %d, %d, %d, %d\n' % p)
    print(len(A.POS), 'sprites')


if __name__ == '__main__':
    main()
