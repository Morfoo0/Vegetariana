# Arte de la escena 1.5 (pesadilla: la cara). Reutiliza el arbol, la puerta y el charco de la 1.3
# (arte/1_3) y anade lo que es solo de esta: la cocina de casa sin color y con el reloj sin agujas,
# alguien demasiado cerca, la ventana con su cortina, las cinco piezas colgadas donde estaba la cortina
# (cuatro fotogramas: giran a la vez hacia ella) y el suelo de la cocina para el charco.
# Uso:  python arte_1_5.py      -> escribe PNG en arte/1_5/
# Lo unico con color es la carne. La cara de ella no existe.
import math, os
import numpy as np
from PIL import Image, ImageFilter

import arte_1_2 as A
import arte_1_3 as T
from arte_1_2 import R, P, E, linea, lamp, hexc, W, H

A.SALIDA = os.path.join(A.AQUI, '1_5')
A.POS.clear()
S = {}

PAL_GRIS = np.array([hexc(c) for c in ('#08060a', '#120d16', '#1d1520', '#2b2029', '#4c4650', '#76707a', '#a8a3a6', '#f2f5e6')])


def gris(base, luz, sp=26, extra=None):
    """Como A.render, pero sin color: lo dibujado se pasa a su luminancia y se reduce a los grises de la paleta."""
    A.g = A.Lienzo()
    base()
    if extra:
        A.g.rec = True; extra(); A.g.rec = False
    m = A.g.m.copy()
    lum = (A.g.a.astype(float) @ np.array([.3, .59, .11])).astype(np.uint8)
    A.g.a = np.dstack([lum, lum, lum])
    vieja, A.PAL = A.PAL, PAL_GRIS
    A.finish(luz, sp)
    A.PAL = vieja
    return A.g.a.copy(), m


# ===================== la cocina, sin color =====================

def cocina():
    A.kitchen(dia=False, nevera=0, hora=(5, 3), colgado='abrigo')
    E(112, 30, 10, 10, '#3d2a22'); E(112, 30, 8, 8, '#efe6cc')      # el reloj, sin agujas


def luz_cocina(x, y):               # ninguna lampara: una claridad que no viene de ningun sitio
    l = lamp(x, y, 150, 70, 150) * .5
    return [.34 + l, .34 + l, .34 + l]


def alguien():
    """Alguien, tan cerca que no cabe en el cuadro y no se le ve la cara: una masa oscura, sin un solo rasgo."""
    im = Image.new('L', (W, H), 0)
    A.g = A.Lienzo()
    A.g.rec = True
    E(262, 40, 58, 74, '#ffffff')
    P([[150, 180], [176, 128], [214, 106], [320, 98], [320, 180]], '#ffffff')
    A.g.rec = False
    im = Image.fromarray((A.g.m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(7))
    d = np.asarray(im, float) / 255
    m = (d - .5) * 2.4 + .5 > T.bayer()
    a = np.zeros((H, W, 3), np.uint8); a[:] = hexc('#08060a')
    a[(d > .78) & (T.ruido(20, 12, 5) > .62)] = hexc('#120d16')
    return a, m


# ===================== la ventana =====================

def pared_ventana(cortina):
    R(0, 0, W, H, '#6f9c96')
    for y in range(100, 152, 13):
        for x in range(0, W, 20):
            R(x, y, 19, 12, '#86b3aa'); R(x, y, 19, 1, '#a5cbbf')
    R(0, 0, W, 5, '#34504e')
    # la ventana
    R(56, 12, 208, 126, '#c8b896'); R(64, 20, 192, 110, '#1a2b48')
    P([[64, 100], [96, 88], [120, 96], [160, 78], [200, 92], [256, 84], [256, 130], [64, 130]], '#0d1526')
    for a, b in ((84, 108), (128, 112), (170, 100), (190, 108), (226, 100)):
        R(a, b, 3, 3, '#e6c070')
    R(158, 20, 4, 110, '#c8b896'); R(64, 73, 192, 4, '#c8b896'); R(48, 136, 224, 7, '#e0d2b0'); R(48, 142, 224, 2, '#7e705c')
    # la encimera y el grifo
    R(0, 158, W, 8, '#d9cdb4'); R(0, 165, W, 3, '#7e705c'); R(0, 168, W, 12, '#8f7a5c')
    P([[36, 158], [36, 132], [58, 132], [58, 142], [53, 142], [53, 138], [42, 138], [42, 158]], '#c6d2d2')
    # la barra
    R(44, 6, 232, 3, '#4a3428'); R(42, 4, 4, 7, '#4a3428'); R(274, 4, 4, 7, '#4a3428')
    if cortina:
        x = 50
        k = 0
        while x < 270:              # pliegues: unos anchos, otros estrechos
            w = (9, 14, 7, 12, 10, 16, 8)[k % 7]
            R(x, 9, w, 128, '#e4e2d6' if k % 2 == 0 else '#a9b1ac')
            R(x, 9, 1, 128, '#f6f3ea' if k % 2 == 0 else '#8a9aa0')
            x += w; k += 1
        R(50, 135, 220, 3, '#a9b1ac')
        for xx in range(52, 270, 11):
            R(xx, 5, 3, 5, '#76707a')


def luz_ventana(x, y):
    l = lamp(x, y, 160, 70, 150) * .42
    return [.42 + l, .42 + l, .42 + l]


GANCHOS = [84, 122, 160, 198, 236]
ORDEN = [0, 1, 3, 2, 4]                 # costillar, pierna, media canal (la larga, en el centro), falda, paletilla
GIRO = [.2, .48, .8, 1.0]               # cuanto se les ve de frente en cada fotograma


def colgadas(k):
    for gx, i in zip(GANCHOS, ORDEN):
        T.poner(gx, 12, 0, .6, None, GIRO[k])
        T.PIEZAS[i]()
    T.T.tinte = None


def luz_colgadas(x, y):             # la misma claridad sin origen; lo mojado brilla
    l = lamp(x, y, 160, 60, 150) * .4
    return [.62 + l, .5 + l * .8, .5 + l * .8]


# ===================== el suelo de la cocina =====================

def suelo():
    R(0, 0, W, H, '#8a5f42')
    for i, y in enumerate(range(0, H, 22)):
        R(0, y, W, 1, '#5a3a28')
        for x in range((i * 53) % 90, W, 90):
            R(x, y, 1, 22, '#5a3a28')
    n = T.ruido(30, 6, 12)
    for i in range(140):
        x, y = (i * 83) % 320, (i * 47) % 180
        if n[y, x] > .5:
            R(x, y, 6 + i % 9, 1, '#a57e56')


def luz_suelo(x, y):
    l = lamp(x, y, 150, 84, 120) * .45
    return [.4 + l, .4 + l, .4 + l]


# ===================== exportar =====================

def main():
    negro = lambda: R(0, 0, W, H, '#000000')
    S['cocina_gris'] = A.fondo('cocina_gris', gris(cocina, luz_cocina)[0])
    a, m = alguien()
    S['alguien'] = A.sprite('alguien', a, m)
    S['ventana_cortina'] = A.fondo('ventana_cortina', gris(lambda: pared_ventana(True), luz_ventana)[0])
    S['ventana_vacia'] = A.fondo('ventana_vacia', gris(lambda: pared_ventana(False), luz_ventana)[0])
    for k in range(4):
        a, m = A.render(negro, luz_colgadas, extra=lambda: colgadas(k))
        S['colgadas_%d' % k] = A.sprite('colgadas_%d' % k, a, m)
    S['suelo_cocina'] = A.fondo('suelo_cocina', gris(suelo, luz_suelo)[0])

    with open(os.path.join(A.SALIDA, 'posiciones.txt'), 'w', encoding='utf-8') as f:
        f.write('nombre, ancho, alto, x, y (esquina inferior izquierda, como las pide AGS)\n')
        for p in A.POS:
            f.write('%s, %d, %d, %d, %d\n' % p)

    # ---- maquetas de los nueve pasos ----
    pos = {p[0]: p for p in A.POS}
    d3 = os.path.join(A.AQUI, '1_3')
    de3 = lambda carpeta, n: Image.open(os.path.join(d3, carpeta, n + '.png'))

    def monta(nombre, capas, texto):
        im = Image.new('RGB', (320, 240), (0, 0, 0))
        for c in capas:
            if isinstance(c, tuple):
                im.paste(c[0], (c[1], c[2]), c[0] if c[0].mode == 'RGBA' else None)
            elif c in pos:
                im.paste(S[c], (pos[c][3], pos[c][4] - pos[c][2]), S[c])
            else:
                im.paste(S[c], (0, 0))
        A.frase(im, texto, 'ella', 188)
        return A.guardar('maquetas', nombre, im)
    M = [monta('1_arbol', [(de3('fondos', 'bosque_arbol'), 0, 0), (de3('sprites', 'arbol_hojas_1'), 54, 0), (de3('sprites', 'pies_2'), 123, 162)], 'Otra vez el árbol. Ya sé el camino.'),
         monta('2_puerta', [(de3('fondos', 'granero_cocina'), 0, 0), (de3('sprites', 'puerta_cocina'), 106, 28), (de3('sprites', 'luz_bajo_puerta_cocina'), 98, 154)], 'La puerta es la de mi cocina.'),
         monta('3_cocina', ['cocina_gris', 'alguien'], 'Hay alguien. Está tan cerca que no le veo la cara.'),
         monta('4_cortina', ['ventana_cortina'], 'Corre. O corro yo.'),
         monta('5_piezas', ['ventana_vacia', 'colgadas_0'], 'Aquí ha pasado algo horrible. No sé si llego tarde o si he sido yo.'),
         monta('6_giran', ['ventana_vacia', 'colgadas_2'], 'No tienen ojos y me miran.'),
         monta('7_mastica', ['ventana_vacia', 'colgadas_3'], 'Le digo que deje de masticar.'),
         monta('8_soy_yo', ['ventana_vacia', 'colgadas_3'], 'Soy yo.'),
         monta('9_charco', ['suelo_cocina', (de3('sprites', 'charco_cerca_2'), 36, 43)], 'Hoy tarda más en irse.')]
    A.hoja('1_pasos', [('paso %d' % (i + 1), m) for i, m in enumerate(M)], 3, 2, (320, 240))
    A.hoja('2_giran', [('colgadas_%d' % k, monta('g%d' % k, ['ventana_vacia', 'colgadas_%d' % k], '').crop((0, 0, 320, 180))) for k in range(4)], 2, 2, (320, 180))
    print(len(A.POS), 'sprites')


if __name__ == '__main__':
    main()
