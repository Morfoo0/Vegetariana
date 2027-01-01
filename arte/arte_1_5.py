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

TEMBLOR = [0, .8, 1.4, 2.1, 2.9, 3.8]    # cuanto se mueven los pliegues en cada pulsacion


def pared_ventana(cortina, tiembla=0, fase=0):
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
        amp = TEMBLOR[tiembla]
        signo = 1 if fase == 0 else -1
        x = 50
        k = 0
        while x < 270:              # pliegues: unos anchos, otros estrechos. Cuelgan de arriba: cuanto mas abajo, mas se mueven
            w = (9, 14, 7, 12, 10, 16, 8)[k % 7]
            for y in range(9, 137):
                d = A.jr(signo * amp * ((y - 9) / 128) ** .7 * math.sin(y * .11 + k * 1.9))
                R(x + d, y, w, 1, '#e4e2d6' if k % 2 == 0 else '#a9b1ac')
                R(x + d, y, 1, 1, '#f6f3ea' if k % 2 == 0 else '#8a9aa0')
            x += w; k += 1
        for xx in range(50, 270, 5):                                    # el bajo, que tampoco esta quieto
            R(xx, 135 + A.jr(signo * amp * .5 * math.sin(xx * .3)), 5, 3, '#a9b1ac')
        for xx in range(52, 270, 11):
            R(xx, 5, 3, 5, '#76707a')


def corre(x, pose):
    """Quien corre detras de la cortina: solo el bulto. x: por donde va. pose 0 o 1: la zancada."""
    y = 30
    E(x + 6, y + 8, 8, 9, '#ffffff')                                                            # la cabeza, echada hacia delante
    P([[x - 2, y + 2], [x + 2, y + 12], [x - 18, y + 26], [x - 30, y + 22], [x - 16, y + 10]], '#ffffff')           # el pelo, que se queda atras
    P([[x + 2, y + 16], [x + 14, y + 18], [x + 8, y + 58], [x - 10, y + 56]], '#ffffff')         # el tronco, inclinado
    if pose == 0:
        P([[x + 10, y + 22], [x + 26, y + 34], [x + 22, y + 40], [x + 6, y + 30]], '#ffffff')    # un brazo delante
        P([[x, y + 22], [x - 16, y + 36], [x - 12, y + 42], [x + 4, y + 30]], '#ffffff')          # y el otro atras
        P([[x + 6, y + 54], [x + 28, y + 76], [x + 24, y + 102], [x + 16, y + 102], [x + 18, y + 80], [x - 2, y + 60]], '#ffffff')
        P([[x - 8, y + 54], [x - 22, y + 78], [x - 40, y + 86], [x - 42, y + 80], [x - 28, y + 72], [x - 12, y + 50]], '#ffffff')
    else:
        P([[x + 10, y + 22], [x + 18, y + 40], [x + 12, y + 44], [x + 4, y + 28]], '#ffffff')
        P([[x, y + 22], [x - 10, y + 40], [x - 4, y + 44], [x + 6, y + 28]], '#ffffff')
        P([[x + 6, y + 54], [x + 10, y + 80], [x, y + 102], [x - 8, y + 102], [x + 1, y + 80], [x - 4, y + 58]], '#ffffff')
        P([[x - 6, y + 54], [x - 2, y + 78], [x - 20, y + 92], [x - 24, y + 86], [x - 10, y + 74], [x - 12, y + 54]], '#ffffff')


CORRE_X = [0, 78, 112, 146, 182, 220]       # por donde va en cada pulsacion: cruza la ventana
CORRE_SE_VE = [0, .2, .3, .4, .5, .62]      # y cuanto se marca


def cortina(tiembla, fase):
    """Un fotograma de la cortina: tiembla, y detras se marca la silueta. Devuelve la imagen ya en grises."""
    def dibuja():
        pared_ventana(True, tiembla, fase)
        if not tiembla:
            return
        lienzo = A.g
        A.g = A.Lienzo(); A.g.rec = True
        corre(CORRE_X[tiembla] + fase * 5, (tiembla + fase) % 2)
        m = A.g.m
        A.g = lienzo
        d = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2)), float) / 255
        d[:9] = 0; d[137:] = 0; d[:, :50] = 0; d[:, 270:] = 0              # solo sobre la tela
        A.g.a = (A.g.a * (1 - d * CORRE_SE_VE[tiembla])[..., None]).astype(np.uint8)
    return gris(dibuja, luz_ventana)[0]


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


def reflejo(f):
    """Paso 8: en el cristal, en el hueco que dejan las piezas, alguien con el pelo largo. Sin un solo rasgo. Mastica.
    f 0..2: la mandibula baja y sube, y un carrillo se llena y luego el otro."""
    cx, cy = 216, 101
    baja = (0, 2, 1)[f]
    E(cx, cy - 3, 20, 20, '#4c4650')                                                    # el cristal le perfila el pelo: sin eso no se la ve
    P([[cx - 20, cy - 3], [cx - 24, 130], [cx - 8, 130], [cx - 10, cy + 4]], '#4c4650')
    P([[cx + 20, cy - 3], [cx + 24, 130], [cx + 8, 130], [cx + 10, cy + 4]], '#4c4650')
    E(cx, cy - 3, 19, 19, '#08060a')                                                    # el pelo, que cae hasta el alfeizar
    P([[cx - 19, cy - 3], [cx - 23, 130], [cx - 9, 130], [cx - 11, cy + 4]], '#08060a')
    P([[cx + 19, cy - 3], [cx + 23, 130], [cx + 9, 130], [cx + 11, cy + 4]], '#08060a')
    P([[cx - 20, 122], [cx - 32, 126], [cx - 36, 130], [cx + 36, 130], [cx + 32, 126], [cx + 20, 122]], '#2b2029')     # los hombros
    R(cx - 4, cy + 13, 9, 9 + baja, '#5a545e')                                          # el cuello
    E(cx, cy + 1, 11, 14, '#7c7680')                                                    # el ovalo: liso
    P([[cx - 9, cy + 6], [cx + 9, cy + 6], [cx + 6, cy + 15 + baja], [cx - 6, cy + 15 + baja]], '#7c7680')     # la mandibula
    if f == 1:
        E(cx - 9, cy + 9, 4, 4, '#7c7680')                                              # un carrillo
    if f == 2:
        E(cx + 9, cy + 9, 4, 4, '#7c7680')                                              # y luego el otro
    E(cx + 4, cy + 2, 5, 11, '#6a646e')                                                 # sombra a un lado: volumen, no rasgos
    for j in range(3):                                                                  # mechones que cruzan el ovalo
        P([[cx - 9 + j * 8, cy - 14], [cx - 8 + j * 8, cy - 14], [cx - 10 + j * 9 + (j % 2) * 2, cy + 2 + j * 3], [cx - 11 + j * 9 + (j % 2) * 2, cy + 2 + j * 3]], '#08060a')


def en_el_cristal(m):               # el reflejo solo existe en el cristal: ni en el marco ni en los travesanos
    dentro = np.zeros((H, W), bool)
    dentro[20:73, 64:158] = True; dentro[20:73, 162:256] = True; dentro[77:130, 64:158] = True; dentro[77:130, 162:256] = True
    return m & dentro


def luz_reflejo(x, y):              # apenas se ve: es un cristal de noche
    return [.78, .78, .78]


# ===================== el suelo de la cocina =====================

def suelo():                        # las tablas de la cocina, vistas desde arriba: largas, hacia ella, con su veta
    R(0, 0, W, H, '#8a5f42')
    n = T.ruido(40, 5, 12)
    bordes = [160 + (i - 6) * 30 for i in range(13)]
    for i, x0 in enumerate(bordes):
        x1 = 160 + (i - 6) * 41                                         # se abren un poco hacia abajo, como en la cocina
        tono = ('#8a5f42', '#94673f', '#7e5638', '#8a5f42', '#815a3c')[i % 5]
        P([[x0, 0], [x0 + 30, 0], [x1 + 41, H], [x1, H]], tono)
    for i, x0 in enumerate(bordes):
        x1 = 160 + (i - 6) * 41
        linea([[x0, 0], [x1, H]], '#5a3a28')
        linea([[x0 + 1, 0], [x1 + 1, H]], '#6b452c')
        # la veta: trazos largos, a lo largo de la tabla
        for j in range(5):
            t = ((i * 37 + j * 53) % 100) / 100
            fx = 4 + ((i * 11 + j * 7) % 22)
            y0 = int(t * 150); largo = 14 + (i * 5 + j * 9) % 30
            xa = x0 + fx + (x1 - x0) * y0 / H; xb = x0 + fx + (x1 - x0) * (y0 + largo) / H
            linea([[xa, y0], [xb, y0 + largo]], '#a57e56' if n[min(y0, H - 1), int(min(max(xa, 0), W - 1))] > .5 else '#6b452c')
        # donde acaba una tabla y empieza la siguiente: una junta por tira, cada una a su altura
        yj = 18 + (i * 67) % 140
        xj = x0 + (x1 - x0) * yj / H
        R(xj + 1, yj, 30 + (11 * yj) // H, 1, '#5a3a28')
        if i % 3 == 0:                                                  # un nudo de la madera
            E(xj + 14, (yj + 60) % 170 + 4, 2, 3, '#5a3a28')


def luz_suelo(x, y):
    l = lamp(x, y, 150, 84, 120) * .45
    return [.4 + l, .4 + l, .4 + l]


# ===================== exportar =====================

def main():
    negro = lambda: R(0, 0, W, H, '#000000')
    S['cocina_gris'] = A.fondo('cocina_gris', gris(cocina, luz_cocina)[0])
    a, m = alguien()
    S['alguien'] = A.sprite('alguien', a, m)
    S['ventana_cortina'] = A.fondo('ventana_cortina', cortina(0, 0))
    for k in range(1, 6):               # las seis pulsaciones: quieta, y cinco grados de temblor, cada uno con dos fotogramas
        for fase in (0, 1):
            S['cortina_%d_%d' % (k, fase)] = A.fondo('cortina_%d_%d' % (k, fase), cortina(k, fase))
    S['ventana_vacia'] = A.fondo('ventana_vacia', gris(lambda: pared_ventana(False), luz_ventana)[0])
    for k in range(4):
        a, m = A.render(negro, luz_colgadas, extra=lambda: colgadas(k))
        S['colgadas_%d' % k] = A.sprite('colgadas_%d' % k, a, m)
    S['suelo_cocina'] = A.fondo('suelo_cocina', gris(suelo, luz_suelo)[0])
    for f in range(3):                  # el reflejo en el cristal: tres fotogramas, mastica
        a, m = gris(lambda: pared_ventana(False), luz_reflejo, extra=lambda: reflejo(f))
        S['reflejo_%d' % f] = A.celda('reflejo_%d' % f, a, en_el_cristal(m), 178, 77, 256, 130)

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
         monta('4_cortina', ['cortina_4_0'], 'Corre. O corro yo.'),
         monta('5_piezas', ['ventana_vacia', 'colgadas_0'], 'Aquí ha pasado algo horrible. No sé si llego tarde o si he sido yo.'),
         monta('6_giran', ['ventana_vacia', 'colgadas_2'], 'No tienen ojos y me miran.'),
         monta('7_mastica', ['ventana_vacia', 'colgadas_3'], 'Le digo que deje de masticar.'),
         monta('8_soy_yo', ['ventana_vacia', 'reflejo_1', 'colgadas_3'], 'Soy yo.'),
         monta('9_charco', ['suelo_cocina', (de3('sprites', 'charco_cerca_2'), 36, 43)], 'Hoy tarda más en irse.')]
    A.hoja('1_pasos', [('paso %d' % (i + 1), m) for i, m in enumerate(M)], 3, 2, (320, 240))
    A.hoja('3_cortina', [('pulsacion %d' % (k + 1), S['ventana_cortina'] if k == 0 else S['cortina_%d_0' % k]) for k in range(6)], 3, 2, (320, 180))
    A.hoja('4_reflejo', [('reflejo_%d' % f, monta('r%d' % f, ['ventana_vacia', 'reflejo_%d' % f, 'colgadas_3'], '').crop((0, 0, 320, 180))) for f in range(3)]
           + [('solo el reflejo', monta('r_solo', ['ventana_vacia', 'reflejo_1'], '').crop((0, 0, 320, 180)))], 2, 2, (320, 180))
    A.hoja('2_giran', [('colgadas_%d' % k, monta('g%d' % k, ['ventana_vacia', 'colgadas_%d' % k], '').crop((0, 0, 320, 180))) for k in range(4)], 2, 2, (320, 180))
    print(len(A.POS), 'sprites')


if __name__ == '__main__':
    main()
