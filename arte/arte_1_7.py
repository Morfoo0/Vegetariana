# Arte de la escena 1.7 (la cena con el director) y de la puerta cerrada. Todo son escenas completas de 320x180:
# la sala cambia la imagen entera segun la repeticion, el gesto y el camino.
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

import arte_1_6 as M6
import arte_1_2 as A
from arte_1_2 import R, P, E, linea, lamp, W, H

A.SALIDA = os.path.join(A.AQUI, '1_7')
A.POS.clear()
S = {}
jr = A.jr

LAMPARA_Y = {1: 18, 2: 27, 3: 34}       # donde empieza la pantalla: cada vez cuelga mas baja
ESPOSA, DIRECTOR, COMPANERO = (76, 50), (160, 48), (252, 51)       # centro y coronilla
ELLA, MARIDO = (112, 100), (210, 98)
GESTOS = ('normal', 'risa', 'risa2', 'congelada')
PLATO_ELLA = (150, 141)         # a su lado, no detras: se ve siempre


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
    P([[50, 112], [270, 112], [300, 150], [20, 150]], '#94673f'); P([[50, 112], [270, 112], [272, 114], [48, 114]], '#bd9058')
    R(20, 150, 281, 6, '#482c1e'); R(20, 155, 281, 1, '#2c1a14')
    R(30, 156, 7, 24, '#2c1a14'); R(284, 156, 7, 24, '#2c1a14')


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


def servicio(v, copa_llena=True):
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
    plato(PLATO_ELLA[0], PLATO_ELLA[1], 15)             # blanco, limpio, vacio: hace mas ruido que toda la mesa
    # copas, palillos, platillos
    for x, y in ((84, 119), (141, 118), (199, 119), (238, 119)):
        copa(x, y - 8)
    copa(MARIDO[0] + 20, 131, llena=copa_llena); copa(ELLA[0] - 24, 131, llena=False)
    for x, c in ((72, '#74883c'), (250, '#c8703a'), (92, '#dcbc84')):
        P([[x - 6, 136], [x + 7, 136], [x + 5, 139], [x - 4, 139]], '#efe8d8'); R(x - 4, 135, 9, 2, c)
    if v == 3:                                          # siguen llegando platos
        for x in (60, 262):
            plato(x, 128, 12); monton(x, 129, 16, 3, rebosa=True)
        plato(262, 143, 12); monton(262, 144, 16, 2)
    P([[MARIDO[0] + 28, 146], [MARIDO[0] + 44, 145], [MARIDO[0] + 44, 146], [MARIDO[0] + 28, 147]], '#dcbc84')
    P([[170, 145], [186, 144], [186, 145], [170, 146]], '#dcbc84')                      # los palillos de ella, sin tocar
    P([[170, 147], [186, 146], [186, 147], [170, 148]], '#dcbc84')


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
    if gesto == 'baja':                                 # la cabeza agachada: no se le ve la cara
        return
    if gesto == 'normal':
        R(x - 5, y + 8, 2, 2, '#1a1216'); R(x + 3, y + 8, 2, 2, '#1a1216')
        R(x - 6, y + 6, 4, 1, ceja); R(x + 2, y + 6, 4, 1, ceja)
        R(x - 1, y + 11, 2, 1, PIELD)
        R(x - 2, y + 14, 5, 1, labios)
    else:
        if gesto in ('risa', 'risa2'):
            for d in (-5, 2):                           # ojos en arco
                R(x + d, y + 9, 1, 1, '#1a1216'); R(x + d + 1, y + 8, 2, 1, '#1a1216'); R(x + d + 3, y + 9, 1, 1, '#1a1216')
            R(x - 6, y + 6, 4, 1, ceja); R(x + 2, y + 6, 4, 1, ceja)
            R(x - 7, y + 11, 2, 2, '#ea8a6c'); R(x + 5, y + 11, 2, 2, '#ea8a6c')       # los carrillos, arriba
        else:
            for d in (-6, 2):                           # ojos abiertos del todo, y la pupila en el centro
                R(x + d, y + 7, 4, 3, '#f2f5e6'); R(x + d + 1, y + 8, 2, 2, '#08060a'); R(x + d, y + 6, 4, 1, '#1a1216')
            R(x - 6, y + 4, 4, 1, ceja); R(x + 2, y + 4, 4, 1, ceja)                   # las cejas, arriba, y ahi se quedan
        R(x - 1, y + 11, 2, 1, PIELD)
        if gesto == 'risa2':                                                            # la misma risa, con la boca a medio cerrar
            R(x - 3, y + 13, 6, 2, '#2a0a0e'); R(x - 3, y + 13, 6, 1, '#f2f5e6'); R(x - 4, y + 13, 1, 2, labios); R(x + 3, y + 13, 1, 2, labios)
            return
        R(x - 4, y + 13, 8, 4, '#2a0a0e'); R(x - 4, y + 13, 8, 1, '#f2f5e6')            # la boca abierta, los dientes
        R(x - 3, y + 16, 6, 1, '#d04a3c' if gesto == 'risa' else '#74191d')             # la lengua
        R(x - 5, y + 13, 1, 3, labios); R(x + 4, y + 13, 1, 3, labios)


def director(x, y, gesto='normal'):
    t = T_GESTO.get(gesto, -1)                          # al reir echa la cabeza atras; en el entierro la agacha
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
    if gesto == 'baja':
        E(x, y + 6 + t, 9, 7, '#76707a'); E(x, y + 4 + t, 4, 3, PIEL)                   # la coronilla, con su calva


def esposa(x, y, gesto='normal'):
    t = T_GESTO.get(gesto, -1)
    bl, bld = '#2f6a5a', '#1c4a40'                      # blusa verde oscuro: destaca contra el papel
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
    if gesto == 'baja':
        E(x, y + 8 + t, 9, 8, '#2c1a14'); R(x - 1, y + 2 + t, 1, 8, '#6b452c')          # la raya del pelo


def companero(x, y, gesto='normal'):
    t = T_GESTO.get(gesto, -1)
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
    if gesto == 'baja':
        E(x, y + 6 + t, 8, 7, '#120d16')


T_GESTO = {'normal': 0, 'baja': 4}


def manos(x, y, estado):            # a: separadas, b: juntas (aplauden); quietas: sobre la mesa
    if estado == 'quietas':
        R(x - 12, y + 58, 7, 5, PIEL); R(x + 6, y + 58, 7, 5, PIEL); R(x - 12, y + 62, 7, 1, PIELD); R(x + 6, y + 62, 7, 1, PIELD)
        return
    d = 8 if estado == 'a' else 2
    R(x - d - 5, y + 40, 6, 8, PIEL); R(x + d - 1, y + 40, 6, 8, PIEL); R(x - d - 5, y + 47, 6, 1, PIELD); R(x + d - 1, y + 47, 6, 1, PIELD)
    R(x - d - 6, y + 48, 8, 5, '#f2f5e6'); R(x + d - 2, y + 48, 8, 5, '#f2f5e6')            # los punos de la camisa
    if estado == 'b':
        for a, b in ((-9, 36), (8, 37), (-11, 42), (10, 43)):                              # el golpe
            R(x + a, y + b, 2, 1, '#f2f5e6')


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


def silla_vacia(x, y):              # el entierro: la silla de ella, vacia. Encima, la blusa, doblada
    si, sid = '#6b452c', '#4a2c1e'
    P([[x - 17, y + 56], [x + 17, y + 56], [x + 19, y + 62], [x - 19, y + 62]], si)
    R(x - 10, y + 49, 21, 7, '#1d1520'); R(x - 10, y + 49, 21, 1, '#4c4650'); R(x - 10, y + 52, 21, 1, '#120d16'); R(x + 3, y + 50, 1, 6, '#4c4650')
    R(x - 2, y + 47, 5, 2, '#1d1520')                                                    # el cuello, bien puesto
    silla_delante(x, y)


def rojo_en_ella(x, y):             # despues de iluminar: la lampara le perfila el pelo y los hombros
    for a in range(200, 341, 4):
        R(x + jr(8 * math.cos(math.radians(a))), y + 9 + jr(10 * math.sin(math.radians(a))), 1, 1, '#c03a34')
    linea([[x + 9, y + 19], [x + 14, y + 24], [x + 15, y + 30]], '#c03a34'); linea([[x - 9, y + 19], [x - 14, y + 24]], '#a62a28')
    linea([[x + 8, y + 12], [x + 9, y + 24]], '#a62a28')


def plato_blanco():                 # despues de iluminar: lo mas claro de la mesa, siempre
    x, y, rx = PLATO_ELLA[0], PLATO_ELLA[1], 15
    P([[x - rx, y], [x + rx, y], [x + rx - 3, y + 3], [x - rx + 3, y + 3]], '#ffffff')
    R(x - rx + 3, y + 3, rx * 2 - 6, 1, '#cfe3e6'); R(x - rx + 4, y - 1, rx * 2 - 8, 1, '#ffffff')


def camarero(x, y):                 # de este lado, de espaldas, inclinado hacia el plato de ella con las pinzas
    P([[x - 10, y + 22], [x + 9, y + 20], [x + 13, y + 28], [x + 12, y + 110], [x - 12, y + 110], [x - 14, y + 30]], '#efe8d8')
    P([[x - 10, y + 22], [x - 3, y + 21], [x - 4, y + 110], [x - 12, y + 110], [x - 14, y + 30]], '#b9b2a4')
    R(x - 12, y + 62, 25, 48, '#1d1520'); R(x - 12, y + 62, 25, 3, '#120d16'); R(x - 1, y + 66, 1, 44, '#120d16')    # el delantal, largo
    P([[x - 12, y + 30], [x - 16, y + 34], [x - 24, y + 52], [x - 22, y + 58], [x - 17, y + 54], [x - 10, y + 40]], '#b9b2a4')   # el brazo que sirve
    R(x - 26, y + 56, 5, 4, PIEL); linea([[x - 26, y + 59], [x - 32, y + 64]], '#a8a3a6'); linea([[x - 24, y + 59], [x - 31, y + 66]], '#a8a3a6')
    loncha(x - 37, y + 65, 8, 0)                                                         # la loncha, en el aire, sobre el plato blanco
    R(x - 4, y + 15, 8, 7, PIELD); E(x - 2, y + 9, 7, 8, '#120d16'); R(x - 8, y + 12, 12, 5, '#120d16')     # la cabeza, agachada


def ella_abrigo(x, y):              # en la calle: su abrigo marron, de espaldas
    P([[x - 8, y + 19], [x + 8, y + 19], [x + 13, y + 26], [x + 14, y + 74], [x - 14, y + 74], [x - 13, y + 26]], '#6b452c')
    P([[x - 8, y + 19], [x - 2, y + 19], [x - 3, y + 74], [x - 14, y + 74], [x - 13, y + 26]], '#4a2c1e')
    R(x - 7, y + 74, 5, 14, '#2b2029'); R(x + 2, y + 74, 5, 14, '#2b2029'); R(x - 8, y + 87, 7, 3, '#17121a'); R(x + 2, y + 87, 7, 3, '#17121a')
    E(x, y + 9, 7, 9, '#17121a')
    P([[x - 8, y + 8], [x + 7, y + 8], [x + 9, y + 24], [x + 6, y + 40], [x - 3, y + 43], [x - 9, y + 36], [x - 10, y + 22]], '#17121a')


def calle(f):                       # nieva. Ella camina a su lado
    import random
    R(0, 0, W, H, '#120d16')
    for x, w, h, luces in ((0, 58, 96, 1), (58, 44, 70, 0), (102, 70, 108, 2), (172, 50, 84, 1), (222, 98, 100, 0)):
        R(x, 124 - h, w, h, '#1d1520'); R(x, 124 - h, w, 2, '#a8a3a6')                    # nieve en las cornisas
        for k in range(luces):
            R(x + 10 + k * 22, 124 - h + 16 + k * 14, 7, 9, '#dcbc84')
    R(0, 124, W, 56, '#a8a3a6'); P([[110, 124], [210, 124], [280, 180], [40, 180]], '#cfe3e6')
    R(268, 40, 3, 86, '#2b2029'); R(258, 36, 14, 4, '#2b2029'); R(258, 40, 8, 4, '#f1e2b8')    # la farola
    for i in range(7):                                                                   # las huellas, detras de ellos
        R(128 + (i % 2) * 6 - i, 150 + i * 4, 4, 2, '#76707a'); R(160 + (i % 2) * 6 + i, 150 + i * 4, 4, 2, '#76707a')
    ella_abrigo(124, 62)
    viejos = A.PJ, A.PJD, A.PJO
    A.PJ, A.PJD, A.PJO = '#4c4650', '#2b2029', '#1d1520'
    A.hombre_espaldas(160, 56, f * 2 + 1)
    A.PJ, A.PJD, A.PJO = viejos


def nieve(f):                       # despues de iluminar
    import random
    r = random.Random(77)
    for i in range(150):
        x, y = r.randint(0, W - 1), r.randint(0, H - 1)
        y = (y + f * 9 + (i % 3) * f * 3) % H; x = (x + f * 2) % W
        R(x, y, 1 + (i % 7 == 0), 1, '#f2f5e6')


def luz_calle(x, y):
    l = lamp(x, y, 262, 44, 150)
    return [.3 + l * .8, .34 + l * .72, .46 + l * .5]


# ===================== exportar =====================
# ===================== exportar =====================

def escena(v, gestos, ella=True, mano=None, sirven=False, copa_llena=True):
    def f():
        reservado(v, mesa_puesta=False)
        for (nom, fn, (x, y)), g in zip(ENFRENTE, gestos):
            fn(x, y, g)
            if mano and mano != 'quietas':
                manos(x, y, mano)
        mesa(); servicio(v, copa_llena)
        if mano == 'quietas':
            for nom, fn, (x, y) in ENFRENTE:
                manos(x, y, mano)
        if ella:
            ella_blusa(*ELLA)
        else:
            silla_vacia(*ELLA)
        if sirven:
            camarero(196, 62)
        marido_traje(*MARIDO)
    return f


def despues(v, ella=True):
    def f():
        lampara_encendida(v); plato_blanco()
        if ella:
            rojo_en_ella(*ELLA)
        else:                                               # la blusa, doblada sobre el respaldo: se tiene que ver
            x, y = ELLA
            R(x - 10, y + 26, 21, 13, '#1d1520'); R(x - 10, y + 26, 21, 1, '#76707a'); R(x - 10, y + 38, 21, 1, '#08060a')
            R(x, y + 27, 1, 11, '#4c4650'); R(x - 10, y + 26, 1, 13, '#4c4650'); R(x + 10, y + 26, 1, 13, '#4c4650')
            R(x - 3, y + 24, 7, 2, '#1d1520'); R(x - 3, y + 24, 7, 1, '#76707a'); R(x + 6, y + 30, 1, 1, '#f2f5e6'); R(x + 6, y + 34, 1, 1, '#f2f5e6')
    return f


def main():
    F = {}
    def foto(nombre, v, gestos, luz_=None, **kw):
        ella = kw.get('ella', True)
        a, _ = A.render(escena(v, gestos, **kw), luz_ or luz(v), despues=despues(v, ella))
        F[nombre] = A.fondo(nombre, a)
        return a
    # la mesa en sus tres repeticiones, con los cuatro gestos
    for v in (1, 2, 3):
        for g in GESTOS:
            foto('cena_%d_%s' % (v, g), v, (g, g, g))
        foto('cena_%d_bebida' % v, v, ('normal',) * 3, copa_llena=False)
    foto('camarero', 1, ('normal',) * 3, sirven=True)
    # camino: defenderla. Aplauden; luego las manos se paran y el aplauso sigue
    foto('aplauso_a', 1, ('risa2',) * 3, mano='a'); foto('aplauso_b', 1, ('risa2',) * 3, mano='b')
    foto('aplauso_quieto', 1, ('normal',) * 3, mano='quietas')
    # camino: mentir. Bajan la cabeza; la silla de ella, vacia, con la blusa doblada
    foto('entierro', 1, ('baja',) * 3, ella=False)
    # camino: irse. La calle nevada (dos fotogramas) y la puerta de casa, que da a la misma mesa
    for f in (0, 1):
        a, _ = A.render(lambda: calle(f), luz_calle, despues=lambda: nieve(f))
        F['calle_%d' % f] = A.fondo('calle_%d' % f, a)
    a = foto('tras_la_puerta', 2, ('normal',) * 3)
    def puerta():
        R(0, 0, W, H, '#08060a'); R(96, 8, 128, 172, '#2c1a14'); R(102, 14, 116, 166, '#000000')
    b, _ = A.render(puerta, lambda x, y: [.5, .5, .5])
    b = b.copy(); b[14:180, 102:218] = a[14:180, 102:218]
    b[14:180, 102:104] = (44, 26, 20)
    F['puerta_mesa'] = A.fondo('puerta_mesa', b)
    # la puerta cerrada: el pasillo de casa, fijo
    viejos = A.PJ, A.PJD, A.PJO
    A.PJ, A.PJD, A.PJO = '#4c4650', '#2b2029', '#1d1520'
    a, _ = A.render(lambda: (A.pasillo(0), A.hombre_espaldas(84, 50)), A.luz_pasillo)
    A.PJ, A.PJD, A.PJO = viejos
    F['pasillo_el'] = A.fondo('pasillo_el', a)
    F['pasillo_abierta'] = A.fondo('pasillo_abierta', A.render(lambda: A.pasillo(0), A.luz_pasillo)[0])
    F['pasillo_cerrada'] = A.fondo('pasillo_cerrada', A.render(lambda: A.pasillo(2), A.luz_pasillo)[0])
    # la manana: ella, sentada, mirando la pared. El desayuno, servido
    def manana():
        A.kitchen(dia=True, nevera=0, hora=(-5, 3), colgado=None)
        M6.U.silla(); M6.sentada(157, 64); M6.U.mesa(); A.cuenco(176, 147, 6); A.cuenco(214, 147, 6)
        P([[188, 158], [204, 157], [204, 158], [188, 159]], '#dcbc84'); R(228, 156, 9, 1, '#a8a3a6'); R(236, 155, 3, 3, '#a8a3a6')
    F['manana'] = A.fondo('manana', A.render(manana, A.luz_sol)[0])

    H_ = lambda ns: [(n, F[n]) for n in ns]
    A.hoja('1_reservado', H_(['cena_1_normal', 'cena_2_risa', 'cena_3_congelada']), 1, 3, (W, H))
    A.hoja('2_caminos', H_(['camarero', 'aplauso_a', 'aplauso_b', 'aplauso_quieto', 'entierro', 'cena_1_risa', 'cena_1_risa2', 'calle_0', 'puerta_mesa']), 3, 2, (W, H))
    A.hoja('3_puerta', H_(['pasillo_el', 'pasillo_abierta', 'pasillo_cerrada', 'manana']), 2, 2, (W, H))
    print(len(F), 'escenas')


if __name__ == '__main__':
    main()
