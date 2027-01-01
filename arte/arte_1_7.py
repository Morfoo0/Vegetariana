# Hoja de arte de la escena 1.7 (la cena con el director). SOLO IMAGENES: nada de esto esta importado en AGS.
# El reservado de un restaurante: paneles de papel, una lampara roja y una fuente de carne en el centro.
# Enfrente, de cara: la esposa del director, el director y un companero, cada uno con tres gestos
# (normal, risa y risa congelada). De este lado, de espaldas: ella, con blusa negra, y el marido, sentado.
# La mesa tiene tres versiones, una por repeticion: cada vez mas carne y la lampara mas baja.
# Misma tecnica: se dibuja plano, se ilumina pixel a pixel y se reduce a la paleta con tramado Bayer 4x4.
# Uso:  python arte_1_7.py      -> escribe PNG en arte/1_7/
# La cara de ella no existe: siempre de espaldas.
import math, os
import numpy as np
from PIL import Image

import arte_1_2 as A
from arte_1_2 import R, P, E, linea, lamp, W, H

A.SALIDA = os.path.join(A.AQUI, '1_7')
A.POS.clear()
S = {}
jr = A.jr

LAMPARA_Y = {1: 18, 2: 27, 3: 34}       # donde empieza la pantalla: cada vez cuelga mas baja
ESPOSA, DIRECTOR, COMPANERO = (100, 50), (160, 48), (220, 51)       # centro y coronilla
ELLA, MARIDO = (112, 100), (210, 98)
GESTOS = ('normal', 'risa', 'congelada')


# ===================== el reservado =====================

def paneles():                      # papel sobre un enrejado de madera: la luz de fuera los enciende un poco
    R(0, 0, W, 124, '#2c1a14')
    R(0, 0, W, 6, '#1d1520'); R(0, 6, W, 3, '#482c1e')
    for i in range(5):
        x = 4 + i * 63
        R(x, 10, 60, 102, '#482c1e'); R(x + 3, 13, 54, 96, '#f1e2b8')
        for xx in range(x + 3 + 13, x + 57, 14):
            R(xx, 13, 1, 96, '#94673f')
        for yy in range(13 + 19, 109, 20):
            R(x + 3, yy, 54, 1, '#94673f')
        R(x + 3, 60, 54, 2, '#6b452c')
    R(0, 112, W, 4, '#6b452c'); R(0, 116, W, 8, '#482c1e'); R(0, 123, W, 1, '#2c1a14')
    # el suelo
    R(0, 124, W, 56, '#5a3a28')
    for i in range(12):
        P([[160 + (i - 6) * 30, 124], [161 + (i - 6) * 30, 124], [161 + (i - 6) * 62, 180], [159 + (i - 6) * 62, 180]], '#3d2a22')


def mesa():
    P([[66, 112], [254, 112], [286, 150], [34, 150]], '#94673f'); P([[66, 112], [254, 112], [256, 114], [64, 114]], '#bd9058')
    R(34, 150, 253, 6, '#482c1e'); R(34, 155, 253, 1, '#2c1a14')
    R(44, 156, 7, 24, '#2c1a14'); R(270, 156, 7, 24, '#2c1a14')


def lampara(v):
    ly = LAMPARA_Y[v]
    R(160, 6, 1, ly - 6, '#1d1520')
    P([[152, ly], [169, ly], [176, ly + 12], [145, ly + 12]], '#a62a28')
    P([[152, ly], [156, ly], [151, ly + 12], [145, ly + 12]], '#74191d')
    R(150, ly - 2, 21, 2, '#4a1016')
    for x in range(147, 176, 4):                        # los flecos
        R(x, ly + 12, 1, 3, '#74191d')


def lampara_encendida(v):           # despues de iluminar: la boca de la pantalla no se oscurece
    ly = LAMPARA_Y[v]
    R(148, ly + 12, 26, 1, '#f1e2b8'); R(151, ly + 13, 20, 1, '#ea8a6c')


def loncha(x, y, w, k=0):           # una loncha: roja, con su veta de grasa
    c = ('#a62a28', '#c03a34', '#74191d')[k % 3]
    P([[x, y], [x + w, y - 1], [x + w + 1, y + 2], [x + 1, y + 3]], c)
    R(x + 2, y + 1, max(1, w - 4), 1, '#eba48c'); R(x + 1, y + 3, w, 1, '#4a1016')


def monton(x, y, ancho, capas, rebosa=False):           # carne amontonada sobre un plato o una fuente. x centro, y el borde del plato
    n = 0
    for c in range(capas):
        w = ancho - c * (ancho // (capas + 2))
        k = max(2, w // 9)
        for i in range(k):
            lx = x - w // 2 + i * w // k + (c % 2) * 2
            loncha(lx, y - 3 - c * 3, w // k + 2, n); n += 1
    if rebosa:                                          # cuelga por el borde
        for d in (-ancho // 2 - 2, ancho // 2 - 4):
            P([[x + d, y - 2], [x + d + 6, y - 2], [x + d + 5, y + 4], [x + d + 1, y + 5]], '#a62a28'); R(x + d + 2, y, 1, 4, '#eba48c')


def plato(x, y, rx):
    P([[x - rx, y], [x + rx, y], [x + rx - 3, y + 3], [x - rx + 3, y + 3]], '#efe8d8'); R(x - rx, y, rx * 2, 1, '#ffffff'); R(x - rx + 3, y + 3, rx * 2 - 6, 1, '#b9b2a4')


def copa(x, y, llena=True):
    R(x, y, 5, 6, '#cfe3e6'); R(x + 2, y + 6, 1, 3, '#cfe3e6'); R(x, y + 9, 5, 1, '#a8a3a6')
    if llena:
        R(x + 1, y + 2, 3, 4, '#dcbc84')


def servicio(v):
    """Lo que hay sobre la mesa. 1: una fuente de carne. 2: mas carne; la copa, llena otra vez.
    3: todos los platos rebosan, menos uno: el de ella, blanco, limpio, vacio."""
    # la fuente, en el centro
    P([[124, 126], [196, 126], [190, 133], [130, 133]], '#efe8d8'); R(124, 126, 72, 1, '#ffffff'); R(130, 133, 60, 2, '#b9b2a4')
    monton(160, 127, (56, 62, 68)[v - 1], (1, 3, 5)[v - 1], rebosa=(v == 3))
    # los platos de enfrente
    for x in (ESPOSA[0], COMPANERO[0]):
        plato(x, 117, 11)
        if v == 2:
            monton(x, 118, 14, 1)
        elif v == 3:
            monton(x, 118, 18, 3, rebosa=True)
        else:
            loncha(x - 5, 115, 8, 1)
    plato(DIRECTOR[0], 116, 9)
    if v > 1:
        monton(DIRECTOR[0], 117, 12, v - 1, rebosa=(v == 3))
    # los de este lado: el del marido y el de ella
    plato(MARIDO[0] - 2, 141, 15)
    if v == 1:
        loncha(MARIDO[0] - 9, 139, 9, 0); loncha(MARIDO[0] + 1, 139, 7, 2)
    else:
        monton(MARIDO[0] - 2, 142, 20 if v == 2 else 26, v, rebosa=(v == 3))
    plato(ELLA[0] + 2, 141, 15)                         # blanco, limpio, vacio: hace mas ruido que toda la mesa
    R(ELLA[0] - 8, 142, 20, 1, '#ffffff')
    # copas, palillos, platillos
    for x, y in ((84, 119), (141, 118), (199, 119), (238, 119)):
        copa(x, y - 8)
    copa(MARIDO[0] + 20, 131, llena=True); copa(ELLA[0] - 24, 131, llena=False)
    for x, c in ((72, '#74883c'), (250, '#c8703a'), (92, '#dcbc84')):
        P([[x - 6, 136], [x + 7, 136], [x + 5, 139], [x - 4, 139]], '#efe8d8'); R(x - 4, 135, 9, 2, c)
    if v == 3:                                          # siguen llegando platos
        for x in (60, 262):
            plato(x, 128, 12); monton(x, 129, 16, 3, rebosa=True)
        plato(232, 143, 12); monton(232, 144, 16, 2)
    P([[MARIDO[0] + 28, 146], [MARIDO[0] + 44, 145], [MARIDO[0] + 44, 146], [MARIDO[0] + 28, 147]], '#dcbc84')
    P([[ELLA[0] + 22, 145], [ELLA[0] + 38, 144], [ELLA[0] + 38, 145], [ELLA[0] + 22, 146]], '#dcbc84')
    P([[ELLA[0] + 22, 147], [ELLA[0] + 38, 146], [ELLA[0] + 38, 147], [ELLA[0] + 22, 148]], '#dcbc84')


def reservado(v, mesa_puesta=True):
    paneles()
    lampara(v)
    if mesa_puesta:
        mesa(); servicio(v)


def luz(v):                         # la lampara roja: cuanto mas baja, mas roja la mesa y mas oscuro lo demas
    ly = LAMPARA_Y[v] + 16
    f = (1.0, .92, .82)[v - 1]
    def l(x, y):
        c = lamp(x, y, 160, ly + 30, 118) * 1.02
        p = (np.clip(1 - np.abs(y - 60) / 60, 0, 1) * .1) * f         # el papel, que algo deja pasar
        a = .2 * f
        return [a * 1.1 + c * (1.02 + (v - 1) * .05) + p, a + c * (.8 - (v - 1) * .07) + p * .9, a + c * (.62 - (v - 1) * .08) + p * .7]
    return l


# ===================== los de enfrente =====================
PIEL, PIELD = '#dcaa8a', '#b88068'


def cara(x, y, gesto, labios='#8a5a4c', ceja='#2b2029'):
    """Los rasgos. normal: ojos y boca cerrada. risa: los ojos se cierran en arco y la boca se abre.
    congelada: la misma boca abierta, pero los ojos, abiertos del todo, ya no se rien: miran."""
    if gesto == 'normal':
        R(x - 5, y + 8, 2, 2, '#1a1216'); R(x + 3, y + 8, 2, 2, '#1a1216')
        R(x - 6, y + 6, 4, 1, ceja); R(x + 2, y + 6, 4, 1, ceja)
        R(x - 1, y + 11, 2, 1, PIELD)
        R(x - 2, y + 14, 5, 1, labios)
    else:
        if gesto == 'risa':
            for d in (-5, 2):                           # ojos en arco
                R(x + d, y + 9, 1, 1, '#1a1216'); R(x + d + 1, y + 8, 2, 1, '#1a1216'); R(x + d + 3, y + 9, 1, 1, '#1a1216')
            R(x - 6, y + 6, 4, 1, ceja); R(x + 2, y + 6, 4, 1, ceja)
            R(x - 7, y + 11, 2, 2, '#ea8a6c'); R(x + 5, y + 11, 2, 2, '#ea8a6c')       # los carrillos, arriba
        else:
            for d in (-6, 2):                           # ojos abiertos del todo, y la pupila en el centro
                R(x + d, y + 7, 4, 3, '#f2f5e6'); R(x + d + 1, y + 8, 2, 2, '#08060a'); R(x + d, y + 6, 4, 1, '#1a1216')
            R(x - 6, y + 4, 4, 1, ceja); R(x + 2, y + 4, 4, 1, ceja)                   # las cejas, arriba, y ahi se quedan
        R(x - 1, y + 11, 2, 1, PIELD)
        R(x - 4, y + 13, 8, 4, '#2a0a0e'); R(x - 4, y + 13, 8, 1, '#f2f5e6')            # la boca abierta, los dientes
        R(x - 3, y + 16, 6, 1, '#d04a3c' if gesto == 'risa' else '#74191d')             # la lengua
        R(x - 5, y + 13, 1, 3, labios); R(x + 4, y + 13, 1, 3, labios)


def director(x, y, gesto='normal'):
    t = -1 if gesto != 'normal' else 0                  # al reir echa la cabeza atras
    tr, trd = '#1d1520', '#120d16'
    P([[x - 7, y + 21], [x + 7, y + 21], [x + 18, y + 27], [x + 21, y + 66], [x - 21, y + 66], [x - 18, y + 27]], tr)
    P([[x - 7, y + 21], [x - 2, y + 21], [x - 4, y + 66], [x - 21, y + 66], [x - 18, y + 27]], trd)
    P([[x - 5, y + 21], [x + 5, y + 21], [x, y + 36]], '#f2f5e6')                       # la camisa
    P([[x - 1, y + 23], [x + 2, y + 23], [x + 3, y + 40], [x, y + 43], [x - 2, y + 40]], '#a62a28')     # la corbata
    linea([[x - 5, y + 21], [x - 1, y + 38]], '#4c4650'); linea([[x + 5, y + 21], [x + 1, y + 38]], '#4c4650')
    R(x - 4, y + 17 + t, 9, 5, PIELD)
    E(x, y + 9 + t, 9, 10, PIEL); R(x - 8, y + 15 + t, 17, 4, PIEL)                     # cara ancha, de papada
    R(x - 10, y + 8 + t, 2, 4, PIELD); R(x + 9, y + 8 + t, 2, 4, PIELD)
    P([[x - 9, y + 6 + t], [x - 8, y + 1 + t], [x - 3, y - 1 + t], [x + 5, y - 1 + t], [x + 9, y + 2 + t], [x + 9, y + 6 + t], [x + 6, y + 3 + t], [x - 5, y + 3 + t]], '#76707a')   # cano, hacia atras
    linea([[x - 4, y + 1 + t], [x + 6, y + 2 + t]], '#a8a3a6')
    cara(x, y + t, gesto, ceja='#76707a')


def esposa(x, y, gesto='normal'):
    t = -1 if gesto != 'normal' else 0
    bl, bld = '#cfe3d2', '#9dc0b0'
    P([[x - 6, y + 21], [x + 6, y + 21], [x + 15, y + 27], [x + 17, y + 66], [x - 17, y + 66], [x - 15, y + 27]], bl)
    P([[x - 6, y + 21], [x - 2, y + 21], [x - 4, y + 66], [x - 17, y + 66], [x - 15, y + 27]], bld)
    E(x, y + 8 + t, 11, 10, '#2c1a14'); E(x - 8, y + 12 + t, 4, 6, '#2c1a14'); E(x + 8, y + 12 + t, 4, 6, '#2c1a14')    # la permanente
    for a, b in ((-8, 3), (-3, 0), (4, 0), (8, 4), (-10, 10), (10, 10)):
        R(x + a, y + b + t, 2, 1, '#6b452c')
    R(x - 3, y + 17 + t, 7, 5, PIELD)
    E(x, y + 10 + t, 7, 9, PIEL)
    P([[x - 7, y + 7 + t], [x - 5, y + 2 + t], [x + 5, y + 2 + t], [x + 7, y + 7 + t], [x + 4, y + 5 + t], [x - 3, y + 5 + t]], '#2c1a14')
    R(x - 8, y + 13 + t, 1, 2, '#dcbc84'); R(x + 8, y + 13 + t, 1, 2, '#dcbc84')           # pendientes
    for i in range(-4, 5, 2):                                                           # el collar
        R(x + i, y + 23 + abs(i) // 2 * -1 + 2, 1, 1, '#f2f5e6')
    cara(x, y + 1 + t, gesto, labios='#a62a28')


def companero(x, y, gesto='normal'):
    t = -1 if gesto != 'normal' else 0
    tr, trd = '#31496a', '#1c2d48'
    P([[x - 6, y + 21], [x + 6, y + 21], [x + 16, y + 27], [x + 18, y + 66], [x - 18, y + 66], [x - 16, y + 27]], tr)
    P([[x - 6, y + 21], [x - 2, y + 21], [x - 4, y + 66], [x - 18, y + 66], [x - 16, y + 27]], trd)
    P([[x - 5, y + 21], [x + 5, y + 21], [x, y + 34]], '#f2f5e6')
    P([[x, y + 25], [x + 3, y + 26], [x + 3, y + 40], [x + 1, y + 42], [x - 1, y + 40]], '#dcbc84')     # la corbata, floja y torcida
    R(x - 3, y + 17 + t, 7, 5, PIELD)
    E(x, y + 9 + t, 8, 9, PIEL)                                                         # cara redonda
    R(x - 9, y + 8 + t, 2, 4, PIELD); R(x + 8, y + 8 + t, 2, 4, PIELD)
    P([[x - 8, y + 7 + t], [x - 8, y + 2 + t], [x - 4, y - 1 + t], [x + 5, y - 1 + t], [x + 8, y + 2 + t], [x + 8, y + 7 + t], [x + 6, y + 4 + t], [x - 2, y + 3 + t], [x - 6, y + 5 + t]], '#120d16')
    R(x - 7, y + 11 + t, 2, 2, '#ea8a6c'); R(x + 5, y + 11 + t, 2, 2, '#ea8a6c')            # ha bebido
    cara(x, y + t, gesto)


ENFRENTE = (('esposa', esposa, ESPOSA), ('director', director, DIRECTOR), ('companero', companero, COMPANERO))


# ===================== los de este lado, de espaldas =====================

def silla_delante(x, y):            # el respaldo queda delante de la espalda
    si, sid = '#6b452c', '#4a2c1e'
    R(x - 15, y + 58, 31, 4, si); R(x - 15, y + 61, 31, 1, sid)
    R(x - 15, y + 30, 3, 52, si); R(x + 13, y + 30, 3, 52, si); R(x - 15, y + 30, 1, 52, sid)
    R(x - 15, y + 30, 31, 4, si); R(x - 15, y + 33, 31, 1, sid); R(x - 12, y + 45, 25, 3, si)


def ella_blusa(x, y):               # la espalda muy recta. Blusa negra, fina: se le marca la espalda y nada mas
    ng, ngl, ngo = '#1d1520', '#4c4650', '#120d16'
    P([[x - 9, y + 19], [x + 9, y + 19], [x + 14, y + 24], [x + 14, y + 62], [x - 14, y + 62], [x - 14, y + 24]], ng)
    P([[x - 9, y + 19], [x - 3, y + 19], [x - 4, y + 62], [x - 14, y + 62], [x - 14, y + 24]], ngo)
    P([[x - 14, y + 24], [x - 11, y + 26], [x - 13, y + 50], [x - 17, y + 50], [x - 17, y + 34]], ngo)      # los brazos, pegados al cuerpo
    P([[x + 14, y + 24], [x + 11, y + 26], [x + 13, y + 50], [x + 17, y + 50], [x + 17, y + 34]], ng)
    linea([[x + 12, y + 28], [x + 13, y + 46]], ngl); linea([[x + 9, y + 44], [x + 10, y + 60]], ngl); linea([[x - 1, y + 46], [x - 1, y + 60]], ngl)
    R(x - 17, y + 50, 4, 5, '#b98a72'); R(x + 13, y + 50, 4, 5, '#e0b090')                # las manos, en el regazo: no toca nada
    E(x, y + 9, 7, 9, '#17121a')
    P([[x - 8, y + 8], [x + 7, y + 8], [x + 9, y + 24], [x + 6, y + 40], [x - 3, y + 43], [x - 9, y + 36], [x - 10, y + 22]], '#17121a')
    for i in range(5):
        P([[x - 5 + i * 3, y + 4], [x - 4 + i * 3, y + 4], [x - 5 + i * 3.2, y + 36], [x - 6 + i * 3.2, y + 36]], '#5b5666' if i > 2 else '#2e2734')
    silla_delante(x, y)


def marido_traje(x, y):             # sentado, de espaldas, con el traje de la oficina. Los hombros, caidos
    viejos = A.PJ, A.PJD, A.PJO
    A.PJ, A.PJD, A.PJO = '#4c4650', '#2b2029', '#1d1520'
    A.hombre_sentado(x, y)
    A.PJ, A.PJD, A.PJO = viejos
    R(x - 5, y + 18, 11, 2, '#f2f5e6')


# ===================== exportar =====================

def escena(v, gestos):
    def f():
        reservado(v, mesa_puesta=False)
        for (nom, fn, (x, y)), g in zip(ENFRENTE, gestos):
            fn(x, y, g)
        mesa(); servicio(v)
        ella_blusa(*ELLA); marido_traje(*MARIDO)
    return f


def main():
    # fondos: el reservado vacio y las tres mesas
    for v in (1, 2, 3):
        a, _ = A.render(lambda: reservado(v), luz(v), despues=lambda: lampara_encendida(v))
        S['reservado_%d' % v] = A.fondo('reservado_%d' % v, a)
    # los tres de enfrente, con sus tres gestos, iluminados en su sitio (repeticion 1)
    for nom, fn, (x, y) in ENFRENTE:
        for g in GESTOS:
            a, m = A.render(lambda: reservado(1, False), luz(1), extra=lambda: fn(x, y, g))
            S['%s_%s' % (nom, g)] = A.celda('%s_%s' % (nom, g), a, m, x - 24, y - 4, x + 24, 112)
    a, m = A.render(lambda: reservado(1), luz(1), extra=lambda: ella_blusa(*ELLA))
    S['ella_blusa'] = A.celda('ella_blusa', a, m, ELLA[0] - 20, ELLA[1] - 2, ELLA[0] + 20, 180)
    a, m = A.render(lambda: reservado(1), luz(1), extra=lambda: marido_traje(*MARIDO))
    S['marido_traje'] = A.celda('marido_traje', a, m, MARIDO[0] - 20, MARIDO[1] - 2, MARIDO[0] + 20, 180)
    # la mesa sola, para verla: recorte de cada version
    for v in (1, 2, 3):
        a, m = A.render(lambda: reservado(v, False), luz(v), extra=lambda: (mesa(), servicio(v)), despues=lambda: lampara_encendida(v))
        S['mesa_%d' % v] = A.celda('mesa_%d' % v, a, m, 30, 100, 290, 180)

    with open(os.path.join(A.SALIDA, 'posiciones.txt'), 'w', encoding='utf-8') as f:
        f.write('nombre, ancho, alto, x, y (esquina inferior izquierda, como las pide AGS)\n')
        for p in A.POS:
            f.write('%s, %d, %d, %d, %d\n' % p)

    # ---- maquetas: la escena entera en cada repeticion ----
    M = []
    for v, gestos, titulo in ((1, ('normal', 'normal', 'normal'), 'primera vez'), (2, ('risa', 'risa', 'risa'), 'segunda vez: mas carne, la lampara mas baja'),
                              (3, ('congelada', 'congelada', 'congelada'), 'tercera vez: todos los platos rebosan, menos uno')):
        a, _ = A.render(escena(v, gestos), luz(v), despues=lambda: lampara_encendida(v))
        im = A.guardar('maquetas', 'cena_%d' % v, Image.fromarray(a))
        M.append((titulo, im))
    A.hoja('1_reservado', M, 1, 3, (W, H))
    A.hoja('2_gestos', [('%s: %s' % (nom, g), S['%s_%s' % (nom, g)]) for nom, _, _ in ENFRENTE for g in GESTOS], 3, 6, (48, 66))
    A.hoja('3_de_espaldas', [('ella, blusa negra', S['ella_blusa']), ('el marido', S['marido_traje'])], 2, 5, (40, 82))
    A.hoja('4_mesas', [('mesa %d' % v, S['mesa_%d' % v]) for v in (1, 2, 3)], 1, 3, (260, 80))
    A.hoja('5_fondos', [('reservado %d' % v, S['reservado_%d' % v]) for v in (1, 2, 3)], 3, 2, (W, H))
    print(len(A.POS), 'sprites')


if __name__ == '__main__':
    main()
