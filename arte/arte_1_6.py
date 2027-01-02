# Arte de la escena 1.6 (los meses). La cocina de la 1.1 en tres visitas: en cada una hay menos cosas y menos luz.
#   1: la lampara, el abrigo, el reloj; en la mesa, sopa. Ella, de pie y de espaldas, con su ropa.
#   2: paredes mas desnudas, la ventana sucia, un solo plato. La ropa le queda grande.
#   3: casi todo en penumbra. Dos cuencos, el de ella vacio. Ella, en su silla, de espaldas; la ropa parece de otra.
# Ademas: la nevera abierta (con verdura, vacia) y la que no se abre (unos dedos la sujetan por dentro),
# el rellano con la vecina asomada a su puerta y la mesa vista desde arriba, que se va vaciando entre visitas.
# Misma tecnica: se dibuja plano, se ilumina pixel a pixel y se reduce a la paleta con tramado Bayer 4x4.
# Uso:  python arte_1_6.py      -> escribe PNG en arte/1_6/
# El cuerpo de ella no cambia de una visita a otra: piernas, manos y cabeza miden lo mismo. Solo cambia la tela.
# La cara de ella no existe: siempre de espaldas.
import math, os
import numpy as np
from PIL import Image

import arte_1_2 as A
import arte_1_1 as U
import arte_1_4 as V
from arte_1_2 import R, P, E, linea, lamp, W, H

A.SALIDA = os.path.join(A.AQUI, '1_6')
A.POS.clear()
S = {}
jr = A.jr

ELLA = (54, 60)         # de pie ante la encimera, como en la 1.1: centro y coronilla
SILLA = (157, 66)       # sentada en su silla, la del respaldo: centro y coronilla
PARED, AZULEJO, AZULEJO_L = '#6f9c96', '#86b3aa', '#a5cbbf'


# ===================== la cocina, tres veces =====================

def reloj_tarde():                  # visita 2: la una menos veinte. Vuelve cada vez mas tarde
    E(112, 30, 10, 10, '#3d2a22'); E(112, 30, 8, 8, '#efe6cc')
    for i in range(7):
        R(112 - jr(5.4 * i / 6), 30 + jr(3.2 * i / 6), 1, 1, '#1a1216')
    for i in range(5):
        R(112 + jr(1.6 * i / 4), 30 - jr(4 * i / 4), 2, 1, '#1a1216')
    R(112, 30, 1, 1, '#1a1216')


def sin_reloj():                    # visita 3: queda el clavo y el cerco, mas claro, donde estuvo
    E(112, 30, 10, 10, PARED)
    for t in range(0, 360, 12):
        R(112 + jr(10 * math.cos(math.radians(t))), 30 + jr(10 * math.sin(math.radians(t))), 1, 1, '#86b3aa')
    R(112, 22, 1, 2, '#34504e')


def azulejos(x0, y0, x1, y1):       # repone la pared de azulejos donde habia algo
    R(x0, y0, x1 - x0, y1 - y0, PARED)
    for y in range(52, 98, 8):
        for x in range(0, 180, 10):
            if x + 9 > x0 and x < x1 and y + 7 > y0 and y < y1:
                R(x, y, 9, 7, AZULEJO); R(x, y, 9, 1, AZULEJO_L)


def sin_cucharones(bloque=True):    # visita 2: el bote de los cucharones ya no esta. Visita 3: tampoco el taco
    azulejos(114, 68, 131, 98)
    if bloque:
        R(118, 86, 9, 12, '#6a4a3a'); R(116, 88, 13, 2, '#8a6248')


def sin_nota():                     # la nota de la nevera
    R(182 + 30, 36 + 8, 9, 7, '#dfe5dc')


def gancho():
    R(255, 40, 14, 3, '#4a3428')


def ventana_sucia(mucho=False):     # no se ha limpiado: churretes y una pelicula gris. No se ve la calle
    x, y = 28, 16
    velo = '#2c3c54' if not mucho else '#3a4658'
    for i in range(70 if not mucho else 150):           # la pelicula: puntos sueltos, mas abajo que arriba
        px = x + 3 + (i * 37) % 52; py = y + 3 + ((i * i * 7 + i * 13) % 52)
        if py > y + 12 or i % 3 == 0:
            R(px, py, 1 + i % 2, 1, velo)
    for i in range(5 if not mucho else 9):              # churretes que bajan
        px = x + 6 + (i * 23) % 46; py = y + 5 + (i * 11) % 22
        linea([[px, py], [px + (i % 2), py + 14 + (i * 5) % 16]], '#44546a')
    for a, b in ((10, 44), (24, 46), (36, 40), (42, 44), (49, 40)):      # las luces de enfrente, apagadas por la mugre
        R(x + a, y + b, 2, 2, '#8a7a50' if not mucho else '#3a4658')
    R(x - 3, y + 57, 64, 1, '#b8ac90')                  # polvo en el alfeizar
    if mucho:
        for i in range(8):
            R(x + 4 + i * 6, y + 50 + (i * 3) % 4, 4, 1, '#4c5a6c')


def lampara_apagada():
    U.lampara()
    R(150, 27, 16, 2, '#4a3428')


def cocina(v, nevera=0):
    A.kitchen(dia=False, nevera=0, hora=(5, 3), colgado='abrigo' if v == 1 else None)
    if v == 1:
        U.reloj_diez_y_diez()
    elif v == 2:
        reloj_tarde(); gancho(); sin_cucharones(); sin_nota(); ventana_sucia()
    else:
        sin_reloj(); gancho(); sin_cucharones(False); sin_nota(); ventana_sucia(True)
        R(273, 82, 6, 9, '#c8c0aa')                     # el interruptor, que ya nadie toca
    if nevera:
        nevera_abierta(v)
    U.silla()
    U.lampara()
    U.mesa()


def despues(v):
    def f():
        if v == 1:
            U.lampara_encendida(); U.abrigo()
        elif v == 2:
            R(152, 27, 12, 2, '#dcbc84')                # la bombilla da menos
    return f


def nevera_abierta(v):              # 1: verdura, y la luz de dentro sin nada que iluminar. 2: vacia
    fx, fy = 182, 36
    R(fx + 3, fy + 30, 42, 72, '#f6faee')
    for y in (52, 68, 84):
        R(fx + 3, fy + y, 42, 2, '#a9c0bc')
    R(fx + 7, fy + 90, 33, 11, '#c9d9c8')
    if v == 1:
        E(fx + 14, fy + 47, 6, 4, '#7f9a4c'); E(fx + 12, fy + 46, 3, 2, '#a9bf5a')           # una lechuga
        for i in range(4):                                                                   # cebolletas
            R(fx + 26 + i * 3, fy + 42, 1, 9, '#74883c'); R(fx + 26 + i * 3, fy + 49, 2, 2, '#f2f5e6')
        R(fx + 8, fy + 61, 12, 6, '#f2f5e6'); R(fx + 8, fy + 61, 12, 1, '#cfe3d2')           # tofu
        E(fx + 32, fy + 79, 7, 4, '#445428'); R(fx + 27, fy + 78, 10, 1, '#74883c')          # algas
        E(fx + 16, fy + 96, 6, 4, '#7f9a4c'); R(fx + 26, fy + 94, 9, 5, '#c8743c')           # el cajon
    a = 22
    P([[fx + 48, fy + 29], [fx + 48 + a, fy + 25], [fx + 48 + a, fy + 112], [fx + 48, fy + 103]], '#e9eee4')
    P([[fx + 51, fy + 34], [fx + 45 + a, fy + 31], [fx + 45 + a, fy + 105], [fx + 51, fy + 99]], '#c4d1cb')
    for y in (52, 76, 96):
        P([[fx + 51, fy + y], [fx + 45 + a, fy + y], [fx + 45 + a, fy + y + 4], [fx + 51, fy + y + 3]], '#eef4ea')


def dedos(aprieta=0):               # visita 3: la nevera no se abre. Cede un palmo, y por la rendija, con la luz blanca de dentro detras, los dedos que la sujetan
    fx, fy = 182, 36
    R(fx + 2, fy + 30, 2, 76, '#aab3ae'); R(fx + 4, fy + 30, 1, 76, '#f2f5e6')               # el canto de la puerta, que se ha movido


def dedos_luz(aprieta=0):           # despues de iluminar: la rendija es lo unico blanco de la cocina, y los dedos se recortan contra ella
    fx, fy = 182, 36
    R(fx + 5, fy + 30, 9, 76, '#f6faee'); R(fx + 14, fy + 30, 1, 76, '#cfe3d2')
    sk, skd = '#dcaa8a', '#8a5a4c'
    for i in range(4):                                                                       # cuatro dedos, largos, arriba, doblados sobre el canto
        y = fy + 33 + i * 7
        w = 13 - (i == 0) - 2 * (i == 3)
        R(fx - 1, y, w, 5, sk); R(fx - 1, y + 4, w, 1, skd); R(fx - 1, y, 1, 5, skd)
        R(fx + 4, y, 1, 5, skd); R(fx + 8, y + 1, 1, 3, skd)                                 # los nudillos
        R(fx - 1, y + 1, 3, 3, '#f2f5e6' if not aprieta else '#ffffff')                      # la una; al apretar, se pone blanca
        if aprieta:
            R(fx + 2, y, 3, 5, '#f0cfb0')                                                    # y la yema, tambien


# ===================== las luces =====================

def luz_1(x, y):                    # la lampara, como en la 1.1, ya un poco mas baja
    c = U.luz_calida(x, y)
    return [c[0] * .93, c[1] * .93, c[2] * .93]


def luz_2(x, y):                    # la misma lampara: menos, y ya no es calida
    l = lamp(x, y, 157, 60, 100) * .68
    a = .2
    return [a + l * .84, a * 1.02 + l * .86, a * 1.1 + l * .86]


def luz_3(x, y):                    # la lampara esta apagada. Entra algo por la puerta del pasillo y casi nada por la ventana
    d = lamp(x, y, 300, 118, 124) * .86
    w = lamp(x, y, 57, 45, 44) * .2
    a = .085
    return [a + d * .98 + w * .5, a + d * .9 + w * .8, a * 1.25 + d * .72 + w * 1.3]


LUZ = {1: luz_1, 2: luz_2, 3: luz_3}


def con_nevera(luz):                # la luz blanca de la nevera se suma
    def f(x, y):
        c = luz(x, y)
        n = lamp(x, y, 206, 96, 92) * .55
        return [c[0] + n * .9, c[1] + n * 1.0, c[2] + n * 1.08]
    return f


# ===================== ella =====================
REB, REBD, REBO = '#bd9058', '#94673f', '#6b452c'      # la rebeca
FAL, FALD = '#5b5666', '#4c4650'                       # la falda
BLU = '#e4e2d6'                                        # lo de debajo
SK, SKD, PELO = '#e0b090', '#b98a72', '#17121a'


def pelo_espaldas(x, y):            # el mismo de siempre: le tapa la nuca y media espalda
    E(x, y + 9, 7, 9, PELO)
    P([[x - 8, y + 8], [x + 7, y + 8], [x + 9, y + 24], [x + 6, y + 40], [x - 3, y + 43], [x - 9, y + 36], [x - 10, y + 22]], PELO)
    for i in range(5):
        P([[x - 5 + i * 3, y + 4], [x - 4 + i * 3, y + 4], [x - 5 + i * 3.2, y + 36], [x - 6 + i * 3.2, y + 36]],
          '#5b5666' if i > 2 else '#2e2734')


# De pie, de espaldas, con la ropa de estar en casa: rebeca y falda. g = cuanto le sobra la ropa (0, 1, 2).
# Las piernas, los pies y las manos son los de A.standing(): no cambian. Cambia donde cae el hombro, cuanto
# tapa la manga, por donde va el bajo y cuantas arrugas hace la tela.
def de_pie(x, y, g=0):
    # piernas y pies: identicos en las tres
    P([[x - 7, y + 64], [x - 2, y + 64], [x - 2, y + 84], [x - 6, y + 84]], SK)
    P([[x + 3, y + 64], [x + 8, y + 64], [x + 7, y + 84], [x + 3, y + 84]], SK)
    R(x - 9, y + 83, 7, 3, SK); R(x + 3, y + 83, 8, 3, SK)
    # la falda: mas larga y mas ancha, con mas pliegues
    bajo = y + 69 + g * 4
    af = 16 + g * 2
    P([[x - 11 - g, y + 40], [x + 11 + g, y + 40], [x + af + 1, bajo], [x - af, bajo]], FAL)
    P([[x - 11 - g, y + 40], [x - 3, y + 40], [x - 6, bajo], [x - af, bajo]], FALD)
    for i in range(1 + g * 2):
        px = x - af + 5 + i * (2 * af - 6) // (1 + g * 2)
        linea([[px, y + 50 + (i % 2) * 4], [px + (i % 3) - 1, bajo - 1]], FALD if px > x - 4 else '#3a3440')
    if g:                                               # el bajo ya no cae recto
        for i in range(-af, af, 5):
            R(x + i, bajo, 3, 1, FAL)
    # las manos: en su sitio, y del mismo tamano. La manga las va tapando
    R(x - 16, y + 53, 4, 5, SKD); R(x + 12, y + 53, 4, 5, SK)
    # la rebeca: el cuerpo
    h = 10 + g * 2                                      # hasta donde llega el hombro de la rebeca (el suyo esta en 10)
    cae = g * 2                                         # y cuanto se descuelga
    largo = y + 47 + g * 4
    P([[x - 9, y + 19], [x + 9, y + 19], [x + h, y + 20 + cae], [x + h + 2, y + 40], [x + h + 2, largo], [x - h - 2, largo], [x - h - 2, y + 40], [x - h, y + 20 + cae]], REB)
    P([[x - 9, y + 19], [x - 3, y + 19], [x - 5, largo], [x - h - 2, largo], [x - h - 2, y + 40], [x - h, y + 20 + cae]], REBD)
    R(x - h - 2, largo - 2, 2 * h + 5, 2, REBD)                                      # el elastico del bajo
    if g:                                               # cuelga por un lado mas que por otro
        P([[x + 2, largo], [x + h + 2, largo], [x + h + 2, largo + 1 + g], [x + 6, largo + g]], REB)
    for i in range(g * 2):                              # arrugas: la tela que sobra
        px = x + (-h + 2, h - 3, -2, h - 7)[i]
        linea([[px, y + 30 + i * 2], [px + (1 if i % 2 else -1), y + 38 + i], [px, largo - 4]], REBO)
    # las mangas: salen de mas abajo y llegan mas lejos
    fin = y + 52 + g * 3
    am = 5 + g
    P([[x - h, y + 20 + cae], [x - h + 3, y + 22 + cae], [x - 12, y + 42], [x - 11, fin], [x - 11 - am, fin], [x - 16 - g, y + 40]], REBD)
    P([[x + h, y + 20 + cae], [x + h - 3, y + 22 + cae], [x + 12, y + 42], [x + 12, fin], [x + 12 + am, fin], [x + 16 + g, y + 40]], REB)
    R(x - 11 - am, fin - 1, am + 1, 2, REBO); R(x + 12, fin - 1, am + 1, 2, REBD)      # los punos
    if g:
        linea([[x - 14, y + 34], [x - 13 - g, y + 44]], REBO); linea([[x + 14, y + 33], [x + 15 + g, y + 45]], REBD)
    if g == 2:                                          # el escote se le ha ido a un hombro: asoma lo de debajo
        P([[x + 6, y + 19], [x + 12, y + 20], [x + 13, y + 26], [x + 8, y + 23]], BLU)
    pelo_espaldas(x, y)


# Visita 3: sentada en su silla, de espaldas. La rebeca cuelga por los dos lados del respaldo y las mangas
# llegan mas abajo que el asiento. No se le ve una mano. El respaldo queda delante de su espalda.
def sentada(x, y):
    si, sid = '#6b452c', '#4a2c1e'
    # la falda, que cae del asiento casi hasta el suelo
    P([[x - 13, y + 57], [x + 13, y + 57], [x + 15, y + 76], [x - 14, y + 76]], FAL)
    P([[x - 13, y + 57], [x - 3, y + 57], [x - 5, y + 76], [x - 14, y + 76]], FALD)
    for px in (x - 9, x - 1, x + 6, x + 11):
        linea([[px, y + 60], [px, y + 75]], '#3a3440' if px < x else FALD)
    for i in range(-14, 15, 5):
        R(x + i, y + 76, 3, 1, FAL)
    # la rebeca: los hombros caen por fuera del respaldo
    P([[x - 9, y + 19], [x + 9, y + 19], [x + 15, y + 25], [x + 17, y + 44], [x + 16, y + 58], [x - 16, y + 58], [x - 17, y + 44], [x - 15, y + 25]], REB)
    P([[x - 9, y + 19], [x - 3, y + 19], [x - 5, y + 58], [x - 16, y + 58], [x - 17, y + 44], [x - 15, y + 25]], REBD)
    for px, d in ((x - 12, -1), (x + 11, 1), (x - 6, 1), (x + 5, -1)):
        linea([[px, y + 30], [px + d, y + 42], [px, y + 55]], REBO)
    P([[x + 6, y + 19], [x + 13, y + 21], [x + 15, y + 28], [x + 9, y + 24]], BLU)          # el escote, ido a un hombro
    # las mangas cuelgan a los lados: vacias hasta donde se ve
    P([[x - 15, y + 25], [x - 12, y + 27], [x - 13, y + 50], [x - 14, y + 68], [x - 21, y + 68], [x - 20, y + 46]], REBD)
    P([[x + 15, y + 25], [x + 12, y + 27], [x + 13, y + 50], [x + 14, y + 68], [x + 21, y + 68], [x + 20, y + 46]], REB)
    R(x - 21, y + 67, 8, 2, REBO); R(x + 14, y + 67, 8, 2, REBD)
    linea([[x - 17, y + 40], [x - 18, y + 58]], REBO); linea([[x + 17, y + 40], [x + 18, y + 58]], REBD)
    pelo_espaldas(x, y)
    # la silla: el respaldo, delante de ella
    R(x - 12, y + 31, 3, 44, si); R(x + 9, y + 31, 3, 44, si); R(x - 12, y + 31, 1, 44, sid)
    R(x - 12, y + 33, 24, 4, si); R(x - 12, y + 36, 24, 1, sid); R(x - 9, y + 43, 18, 3, si)
    P([[x - 14, y + 53], [x + 14, y + 53], [x + 16, y + 59], [x - 16, y + 59]], si); R(x - 16, y + 59, 33, 2, sid)


# ===================== la mesa, de lado =====================

def cena(v, comida=False):
    if v == 1:                      # sopa de algas, sin nada; arroz, un platillo
        P([[205, 148], [224, 148], [221, 155], [208, 155]], '#efe8d8'); R(205, 148, 19, 1, '#4a4038')
        R(206, 149, 17, 1, '#445428' if not comida else '#d8d0c0')
        if not comida:
            R(210, 149, 3, 1, '#243018'); R(217, 149, 2, 1, '#74883c')
        P([[142, 153], [155, 153], [153, 156], [144, 156]], '#efe8d8')
        if not comida:
            R(144, 152, 9, 2, '#74883c')
        else:
            R(146, 153, 2, 1, '#74883c')
        A.cuenco(176, 147, 6 if not comida else 0)
        if comida:
            R(173, 148, 2, 1, '#f6f3ea')
            P([[186, 156], [203, 160], [203, 161], [186, 157]], '#dcbc84'); P([[189, 160], [204, 156], [204, 157], [189, 161]], '#dcbc84')
        else:
            P([[188, 158], [204, 157], [204, 158], [188, 159]], '#dcbc84'); P([[188, 160], [204, 159], [204, 160], [188, 161]], '#dcbc84')
        R(228, 156, 9, 1, '#a8a3a6'); R(236, 155, 3, 3, '#a8a3a6')                          # la cuchara
        R(123, 146, 7, 9, '#cfe3e6')
        if not comida:
            R(124, 149, 5, 5, '#8fb6c2')
    elif v == 2:                    # un solo plato: arroz y algo verde
        P([[178, 152], [214, 152], [209, 158], [183, 158]], '#efe8d8'); R(178, 152, 36, 1, '#b9b2a4'); R(184, 158, 25, 1, '#8a8478')
        if not comida:
            E(191, 151, 7, 3, '#f6f3ea'); R(187, 150, 2, 1, '#dcd4c0')
            R(200, 150, 8, 3, '#74883c'); R(202, 149, 4, 1, '#a9bf5a')
            P([[218, 157], [234, 156], [234, 157], [218, 158]], '#dcbc84'); P([[218, 159], [234, 158], [234, 159], [218, 160]], '#dcbc84')
        else:
            R(189, 154, 2, 1, '#f6f3ea'); R(196, 155, 1, 1, '#f6f3ea'); R(203, 154, 2, 1, '#74883c')
            P([[186, 153], [206, 156], [206, 157], [186, 154]], '#dcbc84'); P([[190, 157], [207, 153], [207, 154], [190, 158]], '#dcbc84')
    else:                           # dos cuencos. El de ella, vacio y limpio, delante de su silla
        A.cuenco(157, 151, 0)
        R(150, 152, 14, 1, '#ffffff')
        A.cuenco(218, 151, 4 if not comida else 0)
        if not comida:
            P([[232, 158], [248, 157], [248, 158], [232, 159]], '#dcbc84'); P([[232, 160], [248, 159], [248, 160], [232, 161]], '#dcbc84')
        else:
            R(215, 152, 2, 1, '#f6f3ea')
            P([[209, 150], [229, 152], [229, 153], [209, 151]], '#dcbc84'); P([[211, 154], [230, 150], [230, 151], [211, 155]], '#dcbc84')


# ===================== la mesa, desde arriba =====================
MAD, MADO, MADL = '#b57c50', '#8a5f42', '#d09a62'


def cuenco_arriba(x, y, r, dentro=None, lleno=1.0, sombra=True):
    if sombra:
        E(x + 3, y + 4, r + 1, r + 1, '#6b452c')
    E(x, y, r, r, '#efe8d8'); E(x, y, r - 2, r - 2, '#d8d0c0'); E(x - 1, y - 1, r - 3, r - 3, '#efe8d8')
    for t in range(0, 360, 6):
        R(x + jr((r - 1) * math.cos(math.radians(t))), y + jr((r - 1) * math.sin(math.radians(t))), 1, 1, '#4a88a0')
    if dentro:
        E(x, y, jr((r - 4) * lleno), jr((r - 4) * lleno), dentro)


def palillos_arriba(x, y, cruzados=False):
    if cruzados:
        linea([[x, y], [x + 50, y + 9]], '#dcbc84'); linea([[x + 2, y + 10], [x + 50, y - 2]], '#dcbc84')
        linea([[x, y + 1], [x + 50, y + 10]], '#94673f')
    else:
        for d in (0, 5):
            R(x, y + d, 52, 2, '#dcbc84'); R(x, y + d + 1, 52, 1, '#94673f')


def mesa_arriba(k):
    """La mesa, a vista de pajaro. k 0..4: de la sopa de la primera visita a los dos cuencos de la tercera."""
    R(0, 0, W, H, MAD)
    for i, y in enumerate(range(0, H, 30)):             # las tablas de la mesa
        R(0, y, W, 1, MADO)
        for j in range(5):
            x = (i * 97 + j * 71) % 300
            R(x, y + 6 + (j * 7) % 20, 18 + (i * j * 5) % 30, 1, MADL if (i + j) % 2 else MADO)
    # su sitio, abajo. Enfrente, el de ella
    if k <= 1:
        cuenco_arriba(118, 112, 26, '#f6f3ea', 1.0 if k == 0 else .55)                       # el arroz
        if k == 0:
            for a, b in ((-8, -6), (5, -9), (9, 6), (-4, 9), (0, 0)):
                R(118 + a, 112 + b, 2, 1, '#dcd4c0')
        cuenco_arriba(190, 108, 30, '#445428', 1.0 if k == 0 else .6)                        # la sopa de algas
        if k == 0:
            for a, b in ((-9, -4), (6, -10), (10, 8), (-3, 11)):
                R(190 + a, 108 + b, 5, 2, '#243018')
            R(184, 104, 6, 1, '#74883c')
        cuenco_arriba(96, 48, 14, '#74883c' if k == 0 else None)                             # los platillos
        if k == 0:
            cuenco_arriba(140, 40, 14, '#c8743c'); cuenco_arriba(184, 44, 14, '#a9bf5a')
            E(254, 52, 11, 11, '#6b452c'); E(252, 50, 11, 11, '#cfe3e6'); E(252, 50, 8, 8, '#8fb6c2')    # el vaso
        else:
            E(252, 50, 11, 11, '#cfe3e6'); E(252, 50, 8, 8, '#cfe3e6'); E(252, 50, 9, 1, '#a8a3a6')
        palillos_arriba(232, 126, cruzados=(k == 1))
        R(232, 150, 30, 3, '#a8a3a6'); E(266, 151, 6, 4, '#a8a3a6')                          # la cuchara
    elif k <= 3:
        E(163, 100, 46, 40, '#6b452c'); E(160, 96, 46, 40, '#efe8d8'); E(160, 96, 38, 33, '#f6f3ea'); E(160, 96, 38, 1, '#d8d0c0')
        for t in range(0, 360, 4):
            R(160 + jr(45 * math.cos(math.radians(t))), 96 + jr(39 * math.sin(math.radians(t))), 1, 1, '#b9b2a4')
        if k == 2:                  # arroz y algo verde
            E(146, 94, 18, 14, '#f6f3ea'); E(143, 91, 10, 7, '#ffffff')
            for a, b in ((-8, -4), (4, -6), (8, 5), (-2, 7)):
                R(146 + a, 94 + b, 2, 1, '#dcd4c0')
            P([[166, 84], [186, 88], [184, 106], [168, 108]], '#74883c'); linea([[170, 90], [182, 94]], '#a9bf5a'); linea([[170, 98], [180, 102]], '#445428')
            palillos_arriba(224, 90)
        else:                       # lo que queda
            for a, b in ((-12, -4), (-4, 6), (6, -8), (12, 4), (-18, 8)):
                R(160 + a, 96 + b, 2, 1, '#dcd4c0')
            R(176, 100, 4, 2, '#74883c')
            palillos_arriba(134, 92, cruzados=True)
    else:                           # dos cuencos. El de ella, vacio y limpio
        for bx, by, resto in ((160, 44, False), (160, 132, True)):                           # con borde y fondo: se ve que estan vacios
            cuenco_arriba(bx, by, 28, None)
            E(bx, by, 24, 24, '#b9b2a4'); E(bx - 1, by - 1, 22, 22, '#d8d0c0'); E(bx + 1, by + 2, 17, 17, '#efe8d8')      # la pared, en sombra por un lado
            E(bx + 1, by + 2, 9, 9, '#b9b2a4'); E(bx + 1, by + 2, 8, 8, '#f6f3ea')                                       # el fondo, con su cerco
            if resto:                                                                        # en el suyo, tres granos pegados
                for a_, b_ in ((-5, 6), (4, 9), (8, -3)):
                    R(bx + a_, by + b_, 2, 1, '#ffffff'); R(bx + a_, by + b_ + 1, 2, 1, '#b9b2a4')
        E(150, 33, 5, 3, '#ffffff')                                                          # el de ella brilla: no se ha usado
        palillos_arriba(204, 128)


def luz_mesa(k):
    f = (1.0, .9, .78, .68, .72)[k]
    def luz(x, y):
        l = lamp(x, y, 160, 90, 150) * .7
        a = .34 * f
        return [(a + l) * f * 1.04, (a + l) * f * .96, (a + l * .9) * f * .86 + (1 - f) * .06]
    return luz


# ===================== exportar =====================

def main():
    base = {v: (lambda v=v: cocina(v)) for v in (1, 2, 3)}

    for v in (1, 2, 3):
        a, _ = A.render(base[v], LUZ[v], despues=despues(v))
        S['cocina_%d' % v] = A.fondo('cocina_%d' % v, a)
    # La nevera abierta: la escena entera, con su luz. Va detras de todo.
    for v in (1, 2):
        a, _ = A.render(lambda: cocina(v, nevera=1), con_nevera(LUZ[v]), despues=despues(v))
        S['cocina_%d_nevera' % v] = A.fondo('cocina_%d_nevera' % v, a)
    # La tercera vez no se abre.
    for k in (0, 1):
        a, m = A.render(base[3], LUZ[3], extra=lambda: (dedos(k), dedos_luz(k)), despues=lambda: dedos_luz(k))
        S['dedos_%d' % k] = A.celda('dedos_%d' % k, a, m, 178, 64, 198, 144)

    for v in (1, 2, 3):
        for comida in (False, True):
            nom = 'cena_%d%s' % (v, '_comida' if comida else '')
            a, m = A.render(base[v], LUZ[v], extra=lambda: cena(v, comida))
            S[nom] = A.celda(nom, a, m, 104, 136, 256, 164)

    x, y = ELLA
    for v, g in ((1, 0), (2, 1)):
        a, m = A.render(base[v], LUZ[v], extra=lambda: de_pie(x, y, g))
        if v == 1:
            a, m = U.borde_de_luz(a, m)
        S['ella_%d' % v] = A.celda('ella_%d' % v, a, m, x - 28, y - 2, x + 28, y + 88)
    x, y = SILLA
    a, m = A.render(base[3], LUZ[3], extra=lambda: sentada(x, y))
    S['ella_3'] = A.celda('ella_3', a, m, x - 24, y - 2, x + 24, y + 78)

    S['rellano_vecina'] = A.fondo('rellano_vecina', A.render(lambda: V.rellano(False, True, True), V.luz_rellano)[0])
    for k in range(5):
        S['mesa_arriba_%d' % k] = A.fondo('mesa_arriba_%d' % k, A.render(lambda: mesa_arriba(k), luz_mesa(k))[0])

    with open(os.path.join(A.SALIDA, 'posiciones.txt'), 'w', encoding='utf-8') as f:
        f.write('nombre, ancho, alto, x, y (esquina inferior izquierda, como las pide AGS)\n')
        for p in A.POS:
            f.write('%s, %d, %d, %d, %d\n' % p)

    # ---- maquetas ----
    pos = {p[0]: p for p in A.POS}
    de = lambda carpeta, n: Image.open(os.path.join(A.AQUI, carpeta, 'sprites', n + '.png'))

    def monta(nombre, fondo_, capas):
        im = Image.new('RGB', (W, H)); im.paste(S[fondo_], (0, 0))
        for c in capas:
            if isinstance(c, str):
                sp = S[c]; im.paste(sp, (pos[c][3], pos[c][4] - pos[c][2]), sp)
            else:
                sp = c[0]
                if len(c) > 3 and c[3]:
                    sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
                im.paste(sp, (c[1] - sp.width // 2, c[2] - sp.height), sp)
        S['m_' + nombre] = A.guardar('maquetas', nombre, im)
        return im
    calido, camisa = de('1_1', 'marido_perfil_quieto_calida'), de('1_4', 'marido_perfil_quieto_camisa')
    noche = Image.open(os.path.join(A.AQUI, '1_2', 'sprites', 'marido_perfil_quieto_noche.png')) if os.path.exists(os.path.join(A.AQUI, '1_2', 'sprites', 'marido_perfil_quieto_noche.png')) else camisa
    M = [('primera visita', monta('1_primera', 'cocina_1', ['ella_1', 'cena_1', (calido, 272, 150, True)])),
         ('segunda visita', monta('2_segunda', 'cocina_2', ['ella_2', 'cena_2', (camisa, 272, 150, True)])),
         ('tercera visita', monta('3_tercera', 'cocina_3', ['ella_3', 'cena_3', (noche, 272, 150, True)])),
         ('1: la nevera, verdura', monta('4_nevera_1', 'cocina_1_nevera', ['ella_1', 'cena_1'])),
         ('2: la nevera, vacia', monta('5_nevera_2', 'cocina_2_nevera', ['ella_2', 'cena_2'])),
         ('3: no se abre', monta('6_dedos', 'cocina_3', ['ella_3', 'cena_3', 'dedos_0'])),
         ('2: la vecina', S['rellano_vecina'])]
    A.hoja('1_visitas', M, 3, 2, (W, H))
    A.hoja('2_mesa_arriba', [('mesa %d' % k, S['mesa_arriba_%d' % k]) for k in range(5)], 3, 2, (W, H))
    fig = [(n, S[n]) for n in ('ella_1', 'ella_2', 'ella_3', 'dedos_0', 'dedos_1')]
    A.hoja('3_ella', fig, 5, 5, (56, 90))
    A.hoja('4_cenas', [(n, S[n]) for n in ('cena_1', 'cena_1_comida', 'cena_2', 'cena_2_comida', 'cena_3', 'cena_3_comida')], 2, 3, (152, 28))
    print(len(A.POS), 'sprites')


if __name__ == '__main__':
    main()
