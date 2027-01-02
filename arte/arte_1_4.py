# Arte de la escena 1.4 (la manana de la carne). La cocina de dia de la 1.2, con menos sol:
# la nevera abierta y vacia, el suelo lleno de carne y de bolsas negras, y ella de rodillas y de espaldas.
# Misma tecnica: se dibuja plano, se ilumina pixel a pixel y se reduce a la paleta con tramado Bayer 4x4.
# Uso:  python arte_1_4.py      -> escribe PNG en arte/1_4/
# La cara de ella no existe: siempre de espaldas.
import math, os
import numpy as np
from PIL import Image

import arte_1_2 as A
from arte_1_2 import R, P, E, linea, lamp, W, H

A.SALIDA = os.path.join(A.AQUI, '1_4')
S = {}
jr = A.jr

ELLA = (150, 118)       # centro y coronilla; las plantas de los pies quedan en y + 54
NEGRO_B, NEGRO_L, NEGRO_M = '#1d1520', '#a8a3a6', '#4c4650'


# ===================== la cocina =====================

def reloj_ocho_y_veinte():
    E(112, 30, 10, 10, '#3d2a22'); E(112, 30, 8, 8, '#efe6cc')
    for i in range(7):                                  # la larga, en el cuatro
        R(112 + jr(.866 * i), 30 + jr(.5 * i), 1, 1, '#1a1216')
    for i in range(5):                                  # la corta, pasadas las ocho
        R(111 - jr(.94 * i), 30 + jr(.34 * i), 2, 1, '#1a1216')
    R(112, 30, 1, 1, '#1a1216')


def nevera_abierta_vacia():         # lo saco todo. Queda una lechuga
    fx, fy = 182, 36
    R(fx + 3, fy + 30, 42, 72, '#f6faee')
    for y in (52, 68, 84):
        R(fx + 3, fy + y, 42, 2, '#a9c0bc')
    R(fx + 7, fy + 90, 33, 11, '#c9d9c8')
    E(fx + 16, fy + 96, 6, 4, '#7f9a4c'); E(fx + 14, fy + 95, 3, 2, '#a9bf5a')
    a = 22
    P([[fx + 48, fy + 29], [fx + 48 + a, fy + 25], [fx + 48 + a, fy + 112], [fx + 48, fy + 103]], '#e9eee4')
    P([[fx + 51, fy + 34], [fx + 45 + a, fy + 31], [fx + 45 + a, fy + 105], [fx + 51, fy + 99]], '#c4d1cb')
    for y in (52, 76, 96):
        P([[fx + 51, fy + y], [fx + 45 + a, fy + y], [fx + 45 + a, fy + y + 4], [fx + 51, fy + y + 3]], '#eef4ea')


def telefono():                     # inalambrico, en su base, sobre la encimera
    R(82, 94, 13, 4, '#2b2029'); R(82, 94, 13, 1, '#4c4650')
    R(85, 83, 7, 12, '#1d1520'); R(85, 83, 1, 12, '#4c4650'); R(90, 79, 1, 4, '#1d1520')
    R(86, 85, 5, 3, '#9dc0b0')
    for yy in (89, 91, 93):
        R(87, yy, 1, 1, '#a8a3a6'); R(89, yy, 1, 1, '#a8a3a6')


def bolsa(x, y, w, h, k=0, s=1):    # x centro, y base. Negra, atada y llena: abulta como alguien encogido. s=-1: vuelta del reves
    E(x, y - h * .46, w / 2, h * .48, NEGRO_B)
    E(x - s * w * .2, y - h * .3, w * .34, h * .3, NEGRO_B); E(x + s * w * .22, y - h * .27, w * .32, h * .28, NEGRO_B)
    R(x - w * .42, y - 2, w * .84, 2, '#120d16')
    # el nudo: dos orejas
    P([[x - 2, y - h * .9], [x + 2, y - h * .9], [x + s * 6, y - h - 5 + k], [x + s, y - h - 1], [x - s * 5, y - h - 6 - k]], NEGRO_B)
    R(x - 1, y - h * .9 - 2, 3, 2, '#120d16')
    # el plastico brilla y hace arrugas
    linea([[x - s * w * .3, y - h * .62], [x - s * w * .18, y - h * .8], [x - s * w * .04, y - h * .86]], NEGRO_L)
    linea([[x - s * w * .36, y - h * .4], [x - s * w * .32, y - h * .52]], NEGRO_M)
    linea([[x + s * w * .1, y - h * .78], [x + s * w * .22, y - h * .6], [x + s * w * .2, y - h * .42]], NEGRO_M)
    linea([[x - s * w * .05, y - h * .82], [x - s * w * .1, y - h * .5], [x - s * w * .02, y - h * .3]], NEGRO_M)
    linea([[x + s * w * .3, y - h * .5], [x + s * w * .34, y - h * .3]], NEGRO_L)
    R(x - s * 4 - (1 if s < 0 else 0), y - h - 4 - k, 2, 1, NEGRO_L)


def bolsa_abierta(x, y):            # la que esta llenando: la boca abierta y, dentro, lo rojo
    w, h = 28, 22
    E(x, y - h * .45, w / 2, h * .5, NEGRO_B); R(x - w * .42, y - 2, w * .84, 2, '#120d16')
    E(x, y - h + 3, w * .42, 5, '#120d16'); E(x, y - h + 3, w * .3, 3, '#74191d'); R(x - 4, y - h + 2, 6, 2, '#efe8da')
    linea([[x - w * .46, y - h + 4], [x - w * .5, y - h - 2], [x - w * .3, y - h + 1]], NEGRO_B)
    linea([[x + w * .46, y - h + 4], [x + w * .52, y - h - 1], [x + w * .32, y - h + 1]], NEGRO_B)
    linea([[x - w * .3, y - h * .3], [x - w * .34, y - h * .6]], NEGRO_L); linea([[x + w * .12, y - h * .5], [x + w * .2, y - h * .2]], NEGRO_M)


BOLSAS = [(34, 170, 36, 30, 0), (66, 179, 34, 26, 1), (16, 180, 26, 22, 0), (286, 178, 34, 28, 1), (258, 180, 28, 22, 0)]
# x, y de cada paquete (esquina de arriba): montones delante de la nevera y un reguero hacia la encimera
PAQUETES = [(196, 149), (216, 151), (184, 154), (206, 156), (228, 158), (190, 161), (212, 163), (234, 166), (198, 168), (220, 170), (176, 170),
            (202, 152), (210, 159),                                   # los de encima
            (84, 154), (70, 148), (96, 162), (108, 150),
            (244, 152), (238, 172), (88, 170), (60, 151),
            (134, 143), (158, 145), (100, 144), (236, 143), (178, 144), (142, 150), (122, 146), (46, 145), (160, 152), (250, 162), (76, 158), (224, 147)]


def carne_y_bolsas(mas=False):
    for x, y in PAQUETES:
        R(x + 1, y + 8, 20, 1, '#5a3a28'); A.pack(x, y)
    for b in BOLSAS:
        bolsa(*b)
    bolsa_abierta(116, 175)
    if mas:
        bolsa_de_mas()


def bolsa_de_mas():                 # la repeticion: una bolsa mas
    bolsa(232, 180, 34, 30, 1)


def bolsa_ultima(bulto=0):          # la ultima que atan juntos. bulto 1 y 2: algo empuja despacio desde dentro
    x, y = 186, 179
    bolsa(x, y, 32, 28, 0)
    if bulto:
        d = 3 + bulto * 2
        E(x + 14 + bulto, y - 13, d, d + 1, NEGRO_B)
        linea([[x + 13 + bulto * 2, y - 18], [x + 16 + bulto * 2, y - 13], [x + 14 + bulto * 2, y - 8]], NEGRO_L)


def camisa_arrugada():              # colgada del gancho, sin percha y sin planchar
    bl, sm, so = '#f2f5e6', '#a8a3a6', '#76707a'
    R(255, 40, 14, 3, '#482c1e')
    P([[258, 43], [266, 43], [272, 50], [271, 66], [273, 84], [262, 87], [253, 82], [255, 64], [252, 50]], bl)
    P([[252, 50], [255, 49], [254, 70], [250, 78], [247, 76]], bl); P([[272, 50], [275, 54], [276, 72], [272, 73]], bl)
    R(247, 76, 4, 2, sm); R(272, 73, 4, 2, sm)
    P([[258, 43], [262, 48], [260, 51], [256, 46]], '#ffffff'); P([[266, 43], [262, 48], [265, 51], [268, 46]], '#ffffff')
    linea([[262, 49], [263, 86]], sm)
    P([[252, 50], [255, 49], [255, 64], [253, 82], [250, 78], [254, 70]], sm)          # el lado que no ve la ventana... y las arrugas
    for pts in ([[257, 58], [261, 62], [259, 68]], [[270, 56], [266, 61], [269, 70]], [[257, 75], [262, 73], [268, 78]], [[267, 66], [271, 68]]):
        linea(pts, so)
    linea([[258, 43], [252, 50], [247, 76]], so); linea([[266, 43], [272, 50], [276, 72]], so)
    linea([[253, 82], [262, 87], [273, 84]], sm)


def cocina(llena=False, suelo=True, mas=False):
    A.kitchen(dia=True, nevera=2 if llena else 0, hora=(-5, 3), colgado=None)
    reloj_ocho_y_veinte()
    R(255, 40, 14, 3, '#4a3428')                        # el gancho, vacio
    if not llena:
        nevera_abierta_vacia()
    telefono()
    if suelo:
        carne_y_bolsas(mas)


# ===================== ella =====================

# De rodillas, sentada sobre los talones, de espaldas. f: 0 las manos delante, 1 alarga el brazo
# hacia un paquete, 2 se inclina hacia la bolsa.
def arrodillada(x, y, f=0):
    n, nd, s, sd = '#e4e2d6', '#a9b1ac', '#e0b090', '#b98a72'
    dx = (0, 1, -2)[f]
    # las plantas de los pies, bajo el cuerpo
    E(x - 7, y + 51, 5, 3, sd); E(x + 7, y + 51, 5, 3, s); R(x - 11, y + 52, 9, 2, sd); R(x + 3, y + 52, 9, 2, s)
    for i in range(4):
        R(x - 11 + i * 2, y + 53, 1, 1, '#8a5a4c'); R(x + 5 + i * 2, y + 53, 1, 1, '#b98a72')
    # el camison: espalda y caderas
    P([[x - 10 + dx, y + 19], [x + 10 + dx, y + 19], [x + 13, y + 36], [x + 16, y + 49], [x - 16, y + 49], [x - 13, y + 36]], n)
    P([[x - 10 + dx, y + 19], [x - 3 + dx, y + 19], [x - 5, y + 40], [x - 7, y + 49], [x - 16, y + 49], [x - 13, y + 36]], nd)
    R(x - 16, y + 48, 33, 1, nd)
    # los brazos
    if f == 1:
        P([[x + 10 + dx, y + 20], [x + 14 + dx, y + 23], [x + 27, y + 43], [x + 23, y + 45], [x + 11, y + 30]], s); R(x + 23, y + 43, 5, 4, s)
    else:
        P([[x + 10 + dx, y + 20], [x + 13 + dx, y + 24], [x + 16, y + 38], [x + 12, y + 39], [x + 11, y + 30]], s)
    if f == 2:
        P([[x - 10 + dx, y + 20], [x - 14 + dx, y + 23], [x - 26, y + 40], [x - 22, y + 43], [x - 11, y + 30]], sd); R(x - 27, y + 40, 5, 4, sd)
    else:
        P([[x - 11 + dx, y + 20], [x - 8 + dx, y + 22], [x - 12, y + 38], [x - 16, y + 39], [x - 15, y + 30]], sd)
    hx = x + dx
    E(hx, y + 9, 7, 9, '#17121a')
    P([[hx - 8, y + 8], [hx + 7, y + 8], [x + 9, y + 24], [x + 6, y + 40], [x - 3, y + 43], [x - 9, y + 36], [x - 10, y + 22]], '#17121a')
    for i in range(5):
        P([[hx - 5 + i * 3, y + 4], [hx - 4 + i * 3, y + 4], [x - 5 + i * 3.2, y + 36], [x - 6 + i * 3.2, y + 36]],
          '#5b5666' if i > 2 else '#2e2734')


# ===================== el marido, vestido =====================
CAM, CAMD, CAMO = '#e8eae6', '#aab3be', '#76707a'
PAN, PAND, ZAP = '#4c4650', '#2b2029', '#1d1520'
SK, SKD, PELO = A.SK, A.SKD, A.PELO


def arrugas(x, y):                  # la camisa, sin planchar
    for pts in ([[x - 8, y + 32], [x - 3, y + 36], [x - 6, y + 42]], [[x + 3, y + 30], [x + 8, y + 35]], [[x - 2, y + 46], [x + 5, y + 50]], [[x + 6, y + 42], [x + 9, y + 47]]):
        linea(pts, CAMO)


def vestido_espaldas(x, y, f=0):
    izq, der = {1: (3, 0), 3: (0, 3)}.get(f, (0, 0))
    da = {1: 1, 3: -1}.get(f, 0)
    x += da
    P([[x - 9, y + 56], [x - 1, y + 56], [x - 1, y + 91 - izq], [x - 8, y + 91 - izq]], PAND); R(x - 10, y + 90 - izq, 9, 3, ZAP)
    P([[x + 1, y + 56], [x + 9, y + 56], [x + 8, y + 91 - der], [x + 1, y + 91 - der]], PAN); R(x + 1, y + 90 - der, 9, 3, ZAP)
    P([[x - 5, y + 19], [x + 5, y + 19], [x + 12, y + 26], [x + 12, y + 40], [x + 11, y + 59], [x - 11, y + 59], [x - 12, y + 40], [x - 12, y + 26]], CAM)
    P([[x - 5, y + 19], [x - 1, y + 19], [x - 2, y + 59], [x - 11, y + 59], [x - 12, y + 40], [x - 12, y + 26]], CAMD)
    arrugas(x, y)
    P([[x - 13, y + 27], [x - 9, y + 23], [x - 11, y + 57 + da], [x - 16, y + 57 + da]], CAMD); R(x - 16, y + 57 + da, 5, 4, SKD)
    P([[x + 9, y + 23], [x + 13, y + 27], [x + 16, y + 57 - da], [x + 11, y + 57 - da]], CAM); R(x + 11, y + 57 - da, 5, 4, SK)
    R(x - 5, y + 17, 11, 3, '#ffffff'); R(x - 5, y + 19, 11, 1, CAMD)
    R(x - 3, y + 14, 7, 4, SK); R(x - 3, y + 14, 3, 4, SKD)
    E(x, y + 8, 7, 8, SK)
    A.cabeza_espaldas(x, y)


def vestido_perfil(x, y, i=None):
    t = 0 if i is None else 2 * math.pi * i / 6
    ang = 0 if i is None else .42 * math.sin(t)
    c = 0 if i is None else math.cos(t)
    y += 1 if i is not None and abs(math.sin(t)) < .5 else 0
    A._pierna(x, y + 57, -ang, 34, max(0, -c) * 3, 9, PAND, 10, ZAP)
    A._brazo(x, y + 25, ang * .8, 30, 5, CAMO, SKD)
    P([[x - 5, y + 21], [x + 2, y + 20], [x + 6, y + 28], [x + 6, y + 58], [x - 6, y + 58], [x - 7, y + 36], [x - 7, y + 27]], CAM)
    P([[x - 5, y + 21], [x - 2, y + 21], [x - 3, y + 58], [x - 6, y + 58], [x - 7, y + 36], [x - 7, y + 27]], CAMD)
    linea([[x, y + 32], [x + 4, y + 36], [x + 1, y + 42]], CAMO); linea([[x - 1, y + 48], [x + 4, y + 52]], CAMO)
    R(x - 1, y + 18, 7, 3, '#ffffff')
    A._pierna(x, y + 57, ang, 34, max(0, c) * 3, 9, PAN, 10, ZAP)
    A._brazo(x - 1, y + 25, -ang * .8, 30, 5, CAMD, SK)
    R(x, y + 15, 5, 4, SK); R(x, y + 15, 2, 4, SKD)
    E(x + 3, y + 8, 6, 8, SK)
    P([[x - 4, y + 11], [x - 4, y + 4], [x - 1, y], [x + 6, y], [x + 9, y + 3], [x + 6, y + 3], [x + 4, y + 5], [x + 3, y + 9], [x, y + 13], [x - 3, y + 13]], PELO)
    linea([[x + 4, y + 1], [x + 7, y + 3]], '#76707a')
    R(x + 1, y + 8, 2, 3, SKD)
    R(x + 9, y + 9, 2, 2, SK)
    R(x + 3, y + 7, 5, 1, '#08060a'); R(x + 7, y + 6, 3, 4, '#08060a'); R(x + 8, y + 7, 1, 2, '#9dc0b0')
    R(x + 7, y + 13, 2, 1, '#5b3a35')


# De rodillas a su lado, de espaldas, con la camisa puesta. f: 0 y 1, las manos atan.
def vestido_rodillas(x, y, f=0):
    R(x - 11, y + 52, 9, 4, ZAP); R(x + 3, y + 52, 9, 4, ZAP); R(x - 11, y + 55, 9, 1, '#08060a'); R(x + 3, y + 55, 9, 1, '#08060a')
    P([[x - 12, y + 44], [x + 12, y + 44], [x + 14, y + 53], [x - 14, y + 53]], PAN); P([[x - 12, y + 44], [x - 1, y + 44], [x - 2, y + 53], [x - 14, y + 53]], PAND)
    P([[x - 5, y + 19], [x + 5, y + 19], [x + 12, y + 26], [x + 12, y + 46], [x - 12, y + 46], [x - 12, y + 26]], CAM)
    P([[x - 5, y + 19], [x - 1, y + 19], [x - 2, y + 46], [x - 12, y + 46], [x - 12, y + 26]], CAMD)
    for pts in ([[x - 8, y + 30], [x - 3, y + 34], [x - 6, y + 40]], [[x + 3, y + 29], [x + 8, y + 34]], [[x + 5, y + 39], [x + 9, y + 43]]):
        linea(pts, CAMO)
    k = f * 2
    P([[x - 13, y + 27], [x - 9, y + 23], [x - 13 - k, y + 42], [x - 18 - k, y + 41]], CAMD); R(x - 19 - k, y + 40, 5, 4, SKD)
    P([[x + 9, y + 23], [x + 13, y + 27], [x + 15, y + 41 - k], [x + 11, y + 42 - k]], CAM)
    R(x - 5, y + 17, 11, 3, '#ffffff'); R(x - 5, y + 19, 11, 1, CAMD)
    R(x - 3, y + 14, 7, 4, SK); R(x - 3, y + 14, 3, 4, SKD)
    E(x, y + 8, 7, 8, SK)
    A.cabeza_espaldas(x, y)


# ===================== la oficina =====================

def oficina():
    R(0, 0, W, H, '#cfd6d8')
    R(0, 0, W, 10, '#a8a3a6')
    for x in (30, 130, 230):            # los tubos del techo
        R(x, 3, 60, 4, '#ffffff'); R(x - 2, 2, 64, 1, '#76707a')
    R(0, 112, W, 68, '#8a8f96')         # moqueta
    R(0, 110, W, 2, '#76707a')
    for x in (18, 118, 218):            # ventanas con la persiana echada
        R(x, 22, 84, 50, '#a8a3a6'); R(x + 3, 25, 78, 44, '#f2f5e6')
        for y in range(27, 69, 4):
            R(x + 3, y, 78, 1, '#cfd6d8')
    for x in (60, 160, 260):            # tres mesas, tres pantallas, tres espaldas
        R(x - 44, 92, 88, 5, '#bd9058'); R(x - 44, 97, 88, 2, '#6b452c'); R(x - 42, 99, 4, 30, '#4c4650'); R(x + 38, 99, 4, 30, '#4c4650')
        R(x - 14, 66, 28, 22, '#2b2029'); R(x - 12, 68, 24, 17, '#9dc0b0'); R(x - 3, 88, 6, 4, '#4c4650')
        R(x + 22, 84, 12, 8, '#f2f5e6'); R(x - 36, 86, 10, 6, '#dcbc84')
    viejos = A.PJ, A.PJD, A.PJO
    A.PJ, A.PJD, A.PJO = '#4c4650', '#2b2029', '#1d1520'        # todos de traje
    for x in (60, 160, 260):
        A.hombre_sentado(x, 62)
    A.PJ, A.PJD, A.PJO = viejos
    # su mesa, delante, y el maletin cerrado
    R(0, 152, W, 28, '#bd9058'); R(0, 152, W, 2, '#dcbc84')
    R(40, 158, 60, 16, '#f2f5e6'); R(44, 161, 40, 1, '#a8a3a6'); R(44, 165, 48, 1, '#a8a3a6'); R(44, 169, 30, 1, '#a8a3a6')
    maletin_cerrado(190, 146)


def maletin_cerrado(x, y):
    R(x, y, 76, 30, '#6b452c'); R(x, y, 76, 3, '#94673f'); R(x, y + 27, 76, 3, '#482c1e'); R(x, y, 3, 30, '#482c1e')
    R(x + 28, y - 6, 20, 3, '#2c1a14'); R(x + 28, y - 6, 3, 7, '#2c1a14'); R(x + 45, y - 6, 3, 7, '#2c1a14')
    R(x + 14, y + 3, 6, 5, '#dcbc84'); R(x + 56, y + 3, 6, 5, '#dcbc84')


def luz_oficina(x, y):              # luz blanca, de tubo, que no deja sombra
    return [.98, 1.0, 1.04]


def maletin_abierto(gotea=1):       # visto desde arriba: los papeles y, encima, un paquete de carne que gotea
    R(0, 0, W, H, '#bd9058')
    for y in (30, 96, 150):
        R(0, y, W, 1, '#94673f')
    # la tapa, levantada, y el fondo
    P([[52, 6], [268, 6], [274, 62], [46, 62]], '#482c1e'); P([[58, 11], [262, 11], [266, 56], [54, 56]], '#2c1a14')
    R(78, 22, 164, 22, '#482c1e'); R(78, 22, 164, 1, '#6b452c')
    R(40, 62, 240, 6, '#6b452c'); R(86, 63, 14, 4, '#dcbc84'); R(220, 63, 14, 4, '#dcbc84')
    P([[40, 68], [280, 68], [290, 174], [30, 174]], '#6b452c'); P([[48, 74], [272, 74], [280, 168], [40, 168]], '#2c1a14')
    # los papeles
    P([[58, 80], [176, 78], [180, 160], [54, 164]], '#f2f5e6'); P([[150, 84], [262, 80], [268, 158], [152, 162]], '#f2f5e6')
    P([[150, 84], [154, 84], [156, 162], [152, 162]], '#a8a3a6')
    for i in range(11):
        R(64, 88 + i * 6, 70 + (i * 37) % 34, 1, '#a8a3a6'); R(162, 90 + i * 6, 62 + (i * 23) % 38, 1, '#a8a3a6')
    R(64, 84, 46, 2, '#4c4650'); R(162, 86, 40, 2, '#4c4650')
    # lo que ha goteado: empapa el papel
    E(160, 136, 46, 20, '#d04a3c'); E(164, 138, 36, 14, '#a62a28'); E(150, 150, 20, 8, '#a62a28')
    if gotea:
        E(118, 152, 9, 4, '#a62a28'); E(206, 150, 7, 3, '#d04a3c'); R(196, 156, 3, 2, '#a62a28'); R(104, 158, 2, 2, '#a62a28')
    # el paquete: la bandeja, el plastico y la carne
    P([[108, 96], [214, 92], [220, 138], [104, 142]], '#efe8da'); P([[104, 142], [220, 138], [220, 142], [105, 146]], '#b9b2a4')
    P([[116, 101], [206, 98], [211, 132], [113, 136]], '#c03a34')
    P([[124, 106], [170, 103], [176, 116], [150, 126], [122, 122]], '#d04a3c'); P([[178, 108], [202, 106], [204, 126], [182, 128]], '#a62a28')
    for pts in ([[126, 110], [150, 108], [164, 116]], [[130, 126], [150, 122], [170, 128]], [[184, 112], [198, 118]], [[140, 116], [152, 114]]):
        linea(pts, '#eba48c')
    linea([[112, 99], [150, 97], [208, 95]], '#ffffff'); linea([[118, 104], [128, 102]], '#ffffff')     # el plastico brilla
    R(172, 100, 26, 9, '#f2f5e6'); R(175, 103, 16, 1, '#4c4650'); R(175, 106, 10, 1, '#4c4650')            # la etiqueta


def luz_maletin(x, y):
    l = lamp(x, y, 160, 60, 170) * .5
    return [.62 + l, .62 + l, .64 + l]


# ===================== el rellano =====================

def puerta_vecina(asoma=False):    # la de la vecina, entre la escalera y el ascensor. asoma: entreabierta, con la cadena puesta, y ella mirando
    R(66, 34, 44, 114, '#5a4032'); R(70, 38, 36, 110, '#8d775f'); R(99, 86, 4, 6, '#e3c98a'); R(81, 60, 14, 3, '#dcbc84')
    if not asoma:
        return
    # la hoja se abre hacia dentro: un hueco oscuro junto al marco, y en el, ella
    R(70, 38, 15, 110, '#120d16'); R(85, 38, 2, 110, '#5a4032'); R(87, 38, 19, 110, '#7d6852'); R(87, 38, 1, 110, '#94673f')
    R(99, 86, 4, 6, '#e3c98a'); R(89, 60, 12, 3, '#dcbc84')
    # la vecina: medio cuerpo en el hueco. Pelo gris recogido, rebeca, una mano en el canto de la puerta
    R(72, 84, 13, 64, '#6a5a78'); R(72, 84, 4, 64, '#4c4058'); R(76, 96, 1, 52, '#4c4058')          # la rebeca
    R(80, 120, 5, 28, '#8a8478'); R(72, 140, 13, 8, '#3a3440')                                       # la falda asoma
    R(76, 79, 6, 6, '#c89a80')                                                                       # el cuello
    E(78, 70, 6, 8, '#dcaa8a'); R(72, 64, 4, 12, '#120d16')                                          # la cara, media en sombra
    for hx, hy in ((73, 65), (74, 61), (77, 59), (81, 59), (84, 61), (85, 65), (72, 69), (79, 61)):   # el pelo: corto, gris, de permanente
        E(hx, hy, 3, 3, '#a8a3a6')
    for hx, hy in ((74, 60), (78, 58), (82, 59), (85, 63), (72, 66), (76, 62), (81, 62)):             # los rizos
        R(hx, hy, 1, 1, '#f2f5e6'); R(hx + 1, hy + 1, 1, 1, '#76707a')
    R(82, 71, 2, 1, '#b88068'); R(78, 75, 1, 2, '#b88068'); R(77, 80, 4, 1, '#b88068')               # las arrugas, y la papada
    R(79, 69, 3, 1, '#2b2029'); R(80, 70, 1, 1, '#08060a'); R(78, 67, 4, 1, '#76707a')              # un ojo, y la ceja
    R(81, 72, 1, 3, '#b88068'); R(79, 77, 3, 1, '#8a5a4c')                                           # nariz y boca, apretada
    R(84, 92, 5, 7, '#dcaa8a'); R(84, 94, 5, 1, '#b88068'); R(84, 96, 5, 1, '#b88068')               # los dedos, en el canto
    linea([[85, 80], [88, 83], [91, 82]], '#dcbc84')                                                  # la cadena


def bolsa_apretada(x, y, w, h, n):  # una de las del ascensor: cada una con su tono, su bulto, sus arrugas y su nudo. n: cual
    import random
    r = random.Random(n * 7919 + 13)
    tono = ('#1d1520', '#2b2029', '#1d1520', '#241a26')[n % 4]
    E(x, y - h * .5 + 1, w / 2 + 1, h * .5 + 1, '#08060a')                           # la sombra que deja sobre las de detras
    E(x, y - h * .5, w / 2, h * .5, tono)
    for _ in range(2):                                                               # bultos: lo de dentro empuja
        E(x + r.uniform(-.28, .28) * w, y - h * r.uniform(.25, .6), w * r.uniform(.22, .34), h * r.uniform(.2, .32), tono)
    R(x - w * .36, y - 2, w * .72, 2, '#08060a')
    if r.random() < .85:                                                             # el nudo: dos orejas de plastico, arriba o a un lado
        kx = x + r.uniform(-.3, .3) * w; ky = y - h + r.randint(0, 3); d = r.choice((-1, 1))
        P([[kx - 2, ky + 2], [kx + 2, ky + 2], [kx + d * r.randint(4, 7), ky - r.randint(3, 6)], [kx, ky], [kx - d * r.randint(3, 6), ky - r.randint(2, 5)]], '#2b2029')
        R(kx - 1, ky + 1, 3, 2, '#08060a'); R(kx + d * 2, ky - 2, 2, 1, NEGRO_L); R(kx - d * 2, ky - 1, 1, 1, '#a8a3a6')
    for _ in range(r.randint(2, 4)):                                                 # arrugas
        ax, ay = x + r.uniform(-.38, .38) * w, y - h * r.uniform(.15, .8)
        pts = [[ax, ay]]
        for _ in range(r.randint(1, 2)):
            ax += r.uniform(-.22, .22) * w; ay += r.uniform(-.28, .28) * h
            pts.append([ax, min(ay, y - 2)])
        linea(pts, NEGRO_M)
    import math
    a0 = r.uniform(200, 235)                                                         # el plastico brilla: un arco arriba, donde le da el tubo
    arco = [[x + (w / 2 - 2) * math.cos(math.radians(a)), y - h * .5 + (h * .5 - 2) * math.sin(math.radians(a))] for a in range(int(a0), int(a0) + r.randint(30, 60), 8)]
    if len(arco) > 1:
        linea(arco, NEGRO_L)
    for _ in range(r.randint(2, 3)):                                                 # y destellos cortos en los pliegues, casi blancos
        bx, by = x + r.uniform(-.32, .25) * w, y - h * r.uniform(.35, .85)
        linea([[bx, by], [bx + r.uniform(2, 5), by - r.uniform(0, 2)]], '#76707a'); R(bx + 1, by - 1, 1, 1, '#f2f5e6')


# (x, base, ancho, alto): apretadas, cada una de un tamano, de arriba abajo para que las de abajo monten
BOLSAS_ASCENSOR = [(133, 50, 22, 22), (156, 54, 31, 26), (183, 49, 24, 20),
                   (142, 70, 35, 24), (171, 68, 19, 17), (189, 73, 22, 25),
                   (131, 90, 18, 22), (152, 93, 28, 21), (178, 95, 31, 24),
                   (139, 114, 30, 25), (163, 110, 20, 18), (185, 116, 26, 23),
                   (130, 133, 17, 19), (148, 135, 25, 21), (171, 131, 29, 18), (191, 136, 17, 21),
                   (136, 150, 27, 18), (158, 150, 21, 16), (180, 150, 32, 20)]


def rellano(abierto=False, el=True, vecina=False):
    R(0, 0, W, H, '#b9b2a4'); R(0, 0, W, 8, '#76707a')
    R(0, 150, W, 30, '#8a8478')
    for i in range(9):
        P([[i * 40, 150], [i * 40 + 1, 150], [i * 52 - 46, 180], [i * 52 - 48, 180]], '#5b5666')
    R(0, 164, W, 1, '#5b5666'); R(0, 148, W, 2, '#4c4650')
    # la puerta de casa, a la derecha; la de la vecina y la escalera, a la izquierda
    R(258, 34, 46, 114, '#5a4032'); R(262, 38, 38, 110, '#8d775f'); R(266, 86, 4, 6, '#e3c98a'); R(274, 60, 14, 3, '#dcbc84')
    puerta_vecina(vecina)
    R(0, 96, 70, 3, '#4c4650')
    for i in range(6):
        R(i * 12, 99, 2, 51 + i * 2, '#4c4650')
    for i in range(5):
        P([[0, 110 + i * 10], [66 - i * 12, 110 + i * 10], [66 - i * 12, 120 + i * 10], [0, 120 + i * 10]], '#8a8478' if i % 2 else '#76707a')
    # el ascensor
    R(112, 20, 96, 130, '#76707a'); R(118, 28, 84, 122, '#4c4650')
    R(146, 11, 28, 8, '#1d1520'); R(157, 13, 6, 4, '#d04a3c' if abierto else '#dcbc84')
    R(216, 84, 10, 16, '#a8a3a6'); R(219, 88, 4, 4, '#d04a3c' if not abierto else '#f1e2b8')
    if not abierto:
        R(120, 30, 39, 120, '#a8a3a6'); R(161, 30, 39, 120, '#a8a3a6'); R(159, 30, 2, 120, '#2b2029')
        R(124, 34, 2, 112, '#cfe3d2'); R(165, 34, 2, 112, '#cfe3d2'); R(154, 30, 4, 120, '#76707a'); R(196, 30, 4, 120, '#76707a')
    else:
        R(120, 30, 80, 120, '#120d16')
        R(120, 30, 6, 120, '#a8a3a6'); R(194, 30, 6, 120, '#a8a3a6')
        # lleno de bolsas negras, hasta el techo. Ninguna sale del hueco: lo que asoma del marco se recorta
        antes = A.g.a.copy()
        for n, b in enumerate(BOLSAS_ASCENSOR):
            bolsa_apretada(*b, n)
        fuera = np.ones((H, W), bool); fuera[30:150, 126:194] = False
        A.g.a[fuera] = antes[fuera]
    if el:
        vestido_espaldas(224 if vecina else (182 if abierto else 178), 72, 0)


def luz_rellano(x, y):              # un tubo, arriba: blanco y frio
    l = lamp(x, y, 160, 0, 170) * .55
    return [.5 + l * .95, .52 + l, .56 + l * 1.05]


# ===================== luces =====================

def luz_gris(x, y):                 # la misma ventana que en el desayuno, pero esta nublado
    l = lamp(x, y, 57, 50, 120) * .46
    return [.53 + l * .8, .54 + l * .82, .55 + l * .86]


GRIS = lambda x, y: [.7, .7, .7]    # luz fija para el marido cuando anda


# ===================== exportar =====================

def main():
    negro = lambda: R(0, 0, W, H, '#000000')
    base = lambda: cocina()

    S['cocina_carne'] = A.fondo('cocina_carne', A.render(base, luz_gris)[0])
    S['cocina_recogida'] = A.fondo('cocina_recogida', A.render(lambda: cocina(llena=True, suelo=False), luz_gris)[0])
    S['oficina'] = A.fondo('oficina', A.render(oficina, luz_oficina, 14)[0])
    S['maletin'] = A.fondo('maletin', A.render(maletin_abierto, luz_maletin, 20)[0])
    S['rellano'] = A.fondo('rellano', A.render(rellano, luz_rellano)[0])
    S['rellano_abierto'] = A.fondo('rellano_abierto', A.render(lambda: rellano(True), luz_rellano)[0])

    S['camisa_arrugada'] = A.sprite('camisa_arrugada', *A.render(base, luz_gris, extra=camisa_arrugada, despues=camisa_arrugada))
    S['bolsa_mas'] = A.sprite('bolsa_mas', *A.render(base, luz_gris, extra=bolsa_de_mas))
    for k in (0, 1, 2):
        a, m = A.render(base, luz_gris, extra=lambda: bolsa_ultima(k))
        S['bolsa_ultima_%d' % k] = A.celda('bolsa_ultima_%d' % k, a, m, 164, 142, 212, 180)
    x, y = ELLA
    for f in (0, 1, 2):
        a, m = A.render(base, luz_gris, extra=lambda: arrodillada(x, y, f))
        S['ella_rodillas_%d' % f] = A.celda('ella_rodillas_%d' % f, a, m, x - 30, y - 2, x + 30, y + 56)
    for f in (0, 1):
        a, m = A.render(base, luz_gris, extra=lambda: vestido_rodillas(222, 116, f))
        S['marido_rodillas_%d' % f] = A.celda('marido_rodillas_%d' % f, a, m, 198, 114, 246, 174)

    def cel(nom, fn, x0, y0, x1, y1):
        a, m = A.render(negro, GRIS, 20, extra=fn)
        S[nom] = A.celda(nom, a, m, x0, y0, x1, y1)
    for suf, esp, per in (('dia', A.hombre_espaldas, A.hombre_perfil), ('camisa', vestido_espaldas, vestido_perfil)):
        for f in range(4):
            cel('marido_espaldas_%d_%s' % (f, suf), lambda: esp(160, 60, f), 140, 58, 180, 156)
        cel('marido_perfil_quieto_%s' % suf, lambda: per(160, 60), 136, 58, 184, 156)
        for i in range(6):
            cel('marido_perfil_%d_%s' % (i, suf), lambda: per(160, 60, i), 136, 58, 184, 156)

    with open(os.path.join(A.SALIDA, 'posiciones.txt'), 'w', encoding='utf-8') as f:
        f.write('nombre, ancho, alto, x, y (esquina inferior izquierda, como las pide AGS)\n')
        for p in A.POS:
            f.write('%s, %d, %d, %d, %d\n' % p)

    # ---- maquetas ----
    pos = {p[0]: p for p in A.POS}

    def monta(nombre, fondo_, capas):
        im = Image.new('RGB', (W, H)); im.paste(S[fondo_], (0, 0))
        for c in capas:
            if isinstance(c, str):
                sp = S[c]; im.paste(sp, (pos[c][3], pos[c][4] - pos[c][2]), sp)
            else:
                sp = S[c[0]]
                if len(c) > 3 and c[3]:
                    sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
                im.paste(sp, (c[1] - sp.width // 2, c[2] - sp.height), sp)
        S['m_' + nombre] = A.guardar('maquetas', nombre, im)
        return im
    M = [('la manana', monta('1_manana', 'cocina_carne', ['camisa_arrugada', 'ella_rodillas_1', ('marido_perfil_quieto_dia', 278, 152, True)])),
         ('con la camisa', monta('2_camisa', 'cocina_carne', ['ella_rodillas_2', ('marido_espaldas_0_camisa', 150, 152)])),
         ('la repeticion: una bolsa mas', monta('3_repeticion', 'cocina_carne', ['bolsa_mas', 'ella_rodillas_0', ('marido_perfil_2_camisa', 262, 152, True)])),
         ('devolver: la nevera llena', monta('4_devolver', 'cocina_recogida', ['ella_rodillas_1'])),
         ('devolver: la oficina', S['oficina']), ('devolver: el maletin', S['maletin']),
         ('ayudarla: atan juntos', monta('5_ayudar', 'cocina_carne', ['ella_rodillas_0', 'bolsa_ultima_0', 'marido_rodillas_0'])),
         ('ayudarla: algo empuja', monta('6_empuja', 'cocina_carne', ['ella_rodillas_0', 'bolsa_ultima_2', 'marido_rodillas_1'])),
         ('no elegir: el rellano', S['rellano']), ('no elegir: el ascensor', S['rellano_abierto'])]
    A.hoja('1_escena', M, 3, 2, (W, H))
    fig = [(n, S[n]) for n in ('ella_rodillas_0', 'ella_rodillas_1', 'ella_rodillas_2', 'marido_rodillas_0', 'marido_rodillas_1', 'camisa_arrugada', 'bolsa_mas', 'bolsa_ultima_0', 'bolsa_ultima_2')]
    fig += [(n, S[n]) for n in ('marido_espaldas_0_dia', 'marido_perfil_quieto_dia', 'marido_perfil_1_dia', 'marido_espaldas_0_camisa', 'marido_espaldas_1_camisa', 'marido_perfil_quieto_camisa', 'marido_perfil_1_camisa', 'marido_perfil_4_camisa')]
    A.hoja('2_figuras', fig, 9, 3, (62, 100))
    print(len(A.POS), 'sprites')


if __name__ == '__main__':
    main()
