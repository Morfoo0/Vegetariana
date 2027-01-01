# Arte de la escena 1.1 (una esposa sin nada especial). La cocina de la 1.2, la noche de antes:
# lampara calida, nevera cerrada, ella fregando de espaldas, la cena en la mesa y el reloj a las diez y diez.
# Misma tecnica: se dibuja plano, se ilumina pixel a pixel y se reduce a la paleta con tramado Bayer 4x4.
# Uso:  python arte_1_1.py      -> escribe PNG en arte/1_1/
import math, os
import numpy as np
from PIL import Image

import arte_1_2 as A
from arte_1_2 import R, P, E, linea, lamp, W, H

A.SALIDA = os.path.join(A.AQUI, '1_1')
S = {}

LAMPARA = (157, 34)


# ===================== la cocina =====================

def reloj_diez_y_diez():
    E(112, 30, 10, 10, '#3d2a22'); E(112, 30, 8, 8, '#efe6cc')
    for i in range(7):                                  # la larga, a las dos
        R(112 + jr(5.4 * i / 6), 30 - jr(3.2 * i / 6), 1, 1, '#1a1216')
    for i in range(5):                                  # la corta, a las diez
        R(111 - jr(4 * i / 4), 30 - jr(2.4 * i / 4), 2, 1, '#1a1216')
    R(112, 30, 1, 1, '#1a1216')


jr = A.jr


def lampara():
    R(157, 6, 1, 12, '#2b2029')
    P([[151, 18], [164, 18], [169, 27], [146, 27]], '#bd9058')
    P([[151, 18], [155, 18], [151, 27], [146, 27]], '#94673f')


def lampara_encendida():            # despues de iluminar: la bombilla no se oscurece
    R(150, 27, 16, 2, '#f1e2b8'); R(153, 29, 10, 1, '#dcbc84')


def silla():
    si, sid = '#6b452c', '#4a2c1e'
    R(145, 97, 3, 44, si); R(166, 97, 3, 44, si); R(145, 97, 1, 44, sid)
    R(145, 99, 24, 4, si); R(145, 102, 24, 1, sid); R(148, 109, 18, 3, si)
    P([[143, 119], [171, 119], [173, 125], [141, 125]], si); R(141, 125, 33, 2, sid)
    R(142, 127, 3, 16, sid); R(170, 127, 3, 16, sid)


def camisa_en_la_silla():           # la silueta: lo que ocupa. El detalle se pinta despues de iluminar
    P([[147, 96], [169, 96], [169, 118], [147, 118]], '#f4f5f2')
    R(142, 97, 5, 14, '#f4f5f2'); R(169, 97, 5, 14, '#f4f5f2')
    R(151, 91, 14, 6, '#f4f5f2')


def camisa_detalle():               # doblada sobre el respaldo, recien planchada: el cuello arriba y las mangas dobladas por delante
    bl, cl, sm, so, bt = '#f2f5e6', '#cfe3d2', '#a8a3a6', '#76707a', '#4c4650'
    R(147, 96, 22, 22, bl); R(147, 117, 22, 1, sm); R(147, 97, 1, 20, sm); R(168, 97, 1, 20, sm)
    R(158, 100, 1, 6, sm); R(157, 102, 1, 1, bt)                            # la tapeta y un boton
    for x0, d in ((142, 1), (173, -1)):                                     # cada manga cae del hombro y se dobla hacia dentro
        xs = x0 if d == 1 else x0 - 4
        R(xs, 97, 5, 14, bl); R(x0, 98, 1, 13, so); R(xs, 97, 5, 1, sm)
        R(xs + (4 if d == 1 else 0), 99, 1, 8, sm)
    P([[142, 107], [147, 107], [159, 110], [159, 115], [147, 112], [142, 111]], bl)         # antebrazo izquierdo
    linea([[142, 111], [147, 112], [159, 115]], so); linea([[147, 107], [159, 110]], sm)
    P([[173, 107], [168, 107], [157, 110], [157, 115], [168, 112], [173, 111]], bl)         # el derecho, que monta encima
    linea([[173, 111], [168, 112], [157, 115]], so); linea([[168, 107], [157, 110]], sm)
    R(157, 110, 1, 5, so); R(159, 110, 3, 5, cl); R(162, 111, 1, 4, so); R(160, 112, 1, 1, bt)     # el puno, con su boton
    R(152, 110, 3, 4, cl); R(155, 110, 1, 4, so)
    # el cuello: asoma por encima del respaldo, con sus dos picos
    R(152, 91, 12, 4, bl); R(152, 91, 12, 1, so); R(152, 92, 1, 3, so); R(163, 92, 1, 3, so); R(153, 94, 10, 1, sm)
    P([[151, 94], [157, 96], [155, 101], [150, 98]], bl); P([[164, 94], [158, 96], [160, 101], [165, 98]], bl)
    linea([[151, 94], [150, 98], [155, 101], [157, 96]], so); linea([[164, 94], [165, 98], [160, 101], [158, 96]], so)
    R(157, 96, 2, 3, so)


def abrigo():                       # despues de iluminar: marron, con los mismos tonos que tiene en la cocina de la 1.2
    R(255, 40, 14, 3, '#2c1a14')
    P([[259, 43], [266, 43], [272, 52], [273, 90], [269, 92], [268, 112], [256, 112], [255, 92], [251, 90], [252, 52]], '#6b452c')
    P([[261, 44], [264, 44], [263, 112], [261, 112]], '#482c1e'); P([[266, 46], [271, 53], [272, 88], [269, 88]], '#94673f')
    P([[252, 52], [255, 50], [256, 90], [255, 92], [251, 90]], '#482c1e')
    R(256, 111, 12, 1, '#2c1a14')


def borde_de_luz(a, m, y=60, hasta=36):     # la lampara le perfila el pelo y el hombro: no se pierde contra el mueble
    c = np.array(A.hexc('#f1e2b8'), np.uint8)
    for yy in range(y, y + hasta):              # el ultimo pixel de cada fila, del lado de la lampara
        xs = np.where(m[yy])[0]
        if len(xs):
            a[yy, xs.max()] = c
    cols = np.where(m[y:y + 12].any(0))[0]
    for xx in cols[len(cols) // 2:]:            # y la coronilla, de la mitad hacia la luz
        a[np.where(m[:, xx])[0].min(), xx] = c
    return a, m


def despues():
    lampara_encendida(); abrigo()


def mesa():
    P([[112, 150], [248, 150], [258, 163], [102, 163]], '#b57c50'); P([[112, 150], [248, 150], [249, 152], [111, 152]], '#d09a62')
    R(102, 163, 157, 4, '#6b452c'); R(108, 167, 6, 13, '#4a2c1e'); R(247, 167, 6, 13, '#4a2c1e')


def cena(llena=True):               # carne, sopa y arroz; platillos, palillos y vaso
    # sopa
    P([[205, 148], [224, 148], [221, 155], [208, 155]], '#efe8d8'); R(205, 148, 19, 1, '#4a4038')
    R(206, 149, 17, 1, '#8a6248' if llena else '#d8d0c0')
    # platillos
    for x, c in ((140, '#74883c'), (156, '#c8703a')):
        P([[x - 6, 153], [x + 7, 153], [x + 5, 156], [x - 4, 156]], '#efe8d8')
        if llena:
            R(x - 4, 152, 9, 2, c)
        else:
            R(x - 2, 153, 2, 1, c)
    # arroz
    A.cuenco(176, 147, 6 if llena else 0)
    if not llena:
        R(173, 148, 2, 1, '#f6f3ea')
    # carne
    P([[226, 155], [250, 155], [247, 159], [229, 159]], '#efe8d8'); R(229, 159, 18, 1, '#b9b2a4')
    if llena:
        P([[230, 152], [246, 152], [248, 156], [228, 156]], '#6b452c'); R(231, 152, 14, 1, '#94673f')
        R(234, 154, 3, 1, '#4a1016'); R(241, 153, 3, 1, '#4a1016')
    else:
        R(233, 156, 5, 1, '#6b452c'); R(241, 157, 3, 1, '#6b452c')
    # palillos y vaso
    if llena:
        P([[188, 158], [204, 157], [204, 158], [188, 159]], '#dcbc84'); P([[188, 160], [204, 159], [204, 160], [188, 161]], '#dcbc84')
    else:
        P([[186, 156], [203, 160], [203, 161], [186, 157]], '#dcbc84'); P([[189, 160], [204, 156], [204, 157], [189, 161]], '#dcbc84')
    R(123, 146, 7, 9, '#cfe3e6')
    if llena:
        R(124, 149, 5, 5, '#8fb6c2')


def cocina(nevera=0, camisa=False):
    A.kitchen(dia=False, nevera=nevera, hora=(5, 3), colgado='abrigo')
    reloj_diez_y_diez()
    silla()
    if camisa:
        camisa_en_la_silla()
    lampara()
    mesa()


# Ella friega de espaldas. La cara no existe: es standing() con los codos hacia fuera
# y los antebrazos delante del cuerpo, donde no se ven. b alterna el codo que trabaja.
def fregando(x, y, b=0):
    n, nd, s, sd = '#e4e2d6', '#a9b1ac', '#e0b090', '#b98a72'
    P([[x - 7, y + 64], [x - 2, y + 64], [x - 2, y + 84], [x - 6, y + 84]], s)
    P([[x + 3, y + 64], [x + 8, y + 64], [x + 7, y + 84], [x + 3, y + 84]], s)
    R(x - 9, y + 83, 7, 3, s); R(x + 3, y + 83, 8, 3, s)
    P([[x - 10, y + 19], [x + 10, y + 19], [x + 13, y + 40], [x + 17, y + 69], [x - 16, y + 69], [x - 12, y + 40]], n)
    P([[x - 10, y + 19], [x - 3, y + 19], [x - 5, y + 45], [x - 7, y + 69], [x - 16, y + 69], [x - 12, y + 40]], nd)
    P([[x + 3, y + 40], [x + 5, y + 40], [x + 8, y + 69], [x + 4, y + 69]], nd)
    li, ld = (2, 0) if b == 0 else (0, 2)       # cuanto sale cada codo
    P([[x - 11, y + 20], [x - 8, y + 22], [x - 11 - li, y + 38], [x - 15 - li, y + 39], [x - 15, y + 30]], sd)
    P([[x - 15 - li, y + 39], [x - 11 - li, y + 38], [x - 9, y + 42], [x - 12, y + 44]], sd)
    P([[x + 10, y + 20], [x + 13, y + 24], [x + 16 + ld, y + 38], [x + 12 + ld, y + 39], [x + 11, y + 30]], s)
    P([[x + 16 + ld, y + 38], [x + 12 + ld, y + 39], [x + 10, y + 43], [x + 13, y + 44]], s)
    hx = x + (0 if b == 0 else 1)
    E(hx, y + 9, 7, 9, '#17121a')
    P([[hx - 8, y + 8], [hx + 7, y + 8], [x + 9, y + 24], [x + 6, y + 40], [x - 3, y + 43], [x - 9, y + 36], [x - 10, y + 22]], '#17121a')
    for i in range(5):
        P([[hx - 5 + i * 3, y + 4], [hx - 4 + i * 3, y + 4], [x - 5 + i * 3.2, y + 36], [x - 6 + i * 3.2, y + 36]],
          '#5b5666' if i > 2 else '#2e2734')


# ===================== luces =====================

def luz_calida(x, y):
    # Calida, pero sin amarillear: la pared tiene que seguir siendo la verde azulada de la 1.2.
    l = lamp(x, y, LAMPARA[0], LAMPARA[1] + 26, 118) * .98
    a = .27
    return [a * 1.08 + l * .9, a + l * .84, a * .94 + l * .74]


def luz_nevera_abierta(x, y):       # la luz blanca de la nevera se suma a la de la lampara
    c = luz_calida(x, y)
    n = lamp(x, y, 206, 96, 92) * .55
    return [c[0] + n * .9, c[1] + n * 1.0, c[2] + n * 1.08]


CALIDA = lambda x, y: [.84, .72, .54]      # luz fija para el marido cuando anda


# ===================== exportar =====================

def main():
    negro = lambda: R(0, 0, W, H, '#000000')
    base = lambda: cocina(0, False)

    a, _ = A.render(base, luz_calida, despues=despues)
    S['cocina_cena'] = A.fondo('cocina_cena', a)

    # La nevera abierta: la escena entera, con su luz. Va detras de todo.
    a, _ = A.render(lambda: cocina(1, False), luz_nevera_abierta, despues=despues)
    S['cocina_nevera_abierta'] = A.fondo('cocina_nevera_abierta', a)

    S['camisa_silla'] = A.sprite('camisa_silla', *A.render(base, luz_calida, extra=camisa_en_la_silla, despues=camisa_detalle))
    for nom, llena in (('cena_llena', True), ('cena_vacia', False)):
        a, m = A.render(base, luz_calida, extra=lambda: cena(llena))
        S[nom] = A.celda(nom, a, m, 114, 138, 252, 163)

    for b in (0, 1):
        a, m = borde_de_luz(*A.render(base, luz_calida, extra=lambda: fregando(54, 60, b)))
        S['ella_friega_%d' % b] = A.celda('ella_friega_%d' % b, a, m, 34, 58, 74, 148)
    # La luz de la nevera le da en la espalda y deja de fregar.
    a, m = borde_de_luz(*A.render(lambda: cocina(1, False), luz_nevera_abierta, extra=lambda: A.standing(54, 60, 0)))
    S['ella_quieta_luz'] = A.celda('ella_quieta_luz', a, m, 34, 58, 74, 148)

    def cel(nom, fn, x0, y0, x1, y1):
        a, m = A.render(negro, CALIDA, 20, extra=fn)
        S[nom] = A.celda(nom, a, m, x0, y0, x1, y1)
    for f in range(4):
        cel('marido_espaldas_%d_calida' % f, lambda: A.hombre_espaldas(160, 60, f), 140, 58, 180, 156)
    cel('marido_perfil_quieto_calida', lambda: A.hombre_perfil(160, 60), 136, 58, 184, 156)
    for i in range(6):
        cel('marido_perfil_%d_calida' % i, lambda: A.hombre_perfil(160, 60, i), 136, 58, 184, 156)

    with open(os.path.join(A.SALIDA, 'posiciones.txt'), 'w', encoding='utf-8') as f:
        f.write('nombre, ancho, alto, x, y (esquina inferior izquierda, como las pide AGS)\n')
        for p in A.POS:
            f.write('%s, %d, %d, %d, %d\n' % p)

    # ---- maqueta ----
    im = Image.new('RGB', (W, H))
    im.paste(S['cocina_cena'], (0, 0))
    pos = {p[0]: p for p in A.POS}
    for n in ('camisa_silla', 'ella_friega_0', 'cena_llena'):
        im.paste(S[n], (pos[n][3], pos[n][4] - pos[n][2]), S[n])
    sp = S['marido_espaldas_0_calida']
    im.paste(sp, (262 - 20, 174 - 98), sp)
    A.guardar('maquetas', 'cocina_cena', im)
    im2 = Image.new('RGB', (W, H))
    im2.paste(S['cocina_nevera_abierta'], (0, 0))
    for n in ('camisa_silla', 'ella_quieta_luz', 'cena_llena'):
        im2.paste(S[n], (pos[n][3], pos[n][4] - pos[n][2]), S[n])
    sp = S['marido_espaldas_0_calida']
    im2.paste(sp, (206 - 20, 150 - 98), sp)
    A.guardar('maquetas', 'nevera_abierta', im2)
    hoja = Image.new('RGB', (W * 2 * 2 + 12, H * 2 + 8), (70, 40, 80))
    for k, m in enumerate((im, im2)):
        hoja.paste(m.resize((W * 2, H * 2), Image.NEAREST), (4 + k * (W * 2 + 4), 4))
    A.guardar('hojas', '1_cocina', hoja)
    print(len(A.POS), 'sprites')


if __name__ == '__main__':
    main()
