# Sonidos de la escena 1.7 (la cena con el director), hechos con codigo: nada grabado, nada de terceros.
# Uso:  python generar_sonidos_1_7.py     -> escribe los .wav en esta misma carpeta.
# Mono, 44100 Hz, 16 bits, semilla fija.
import numpy as np

from generar_sonidos import SR, t, filtro, env, poner, guardar

rng = np.random.default_rng(1707)


def ruido(n):
    return rng.standard_normal(n)


# --- El restaurante: murmullo de otras mesas, loza y cubiertos, lejos. Bucle de 6 s --------
def restaurante():
    n = int(SR * 6.0)
    # El murmullo: ruido en la banda de la voz, que sube y baja despacio, varias "mesas" a la vez.
    x = np.zeros(n)
    for k in range(5):
        v = filtro(ruido(n), 220 + k * 90, 900 + k * 350, circular=True)
        lento = filtro(ruido(n), .3, 2.5 + k * .6, circular=True)
        lento = lento / np.max(np.abs(lento))
        x += v / np.max(np.abs(v)) * (.55 + .45 * lento)
    x = x / np.max(np.abs(x)) * .55
    # Loza y cubiertos: golpecitos agudos, sueltos, nunca a compas.
    for _ in range(16):
        f = rng.uniform(2200, 5200)
        m = int(SR * rng.uniform(.04, .12))
        g = np.sin(2 * np.pi * f * np.arange(m) / SR) * env(m, .001, rng.uniform(.01, .03))
        g += .5 * np.sin(2 * np.pi * f * 1.51 * np.arange(m) / SR) * env(m, .001, .012)
        poner(x, g, rng.uniform(0, 5.8), rng.uniform(.08, .22))
    return x


# --- El aplauso: una mesa pequena, tres o cuatro personas, cada una a su ritmo. Bucle de 4 s -
def palmada(tono):
    m = int(SR * .09)
    p = filtro(ruido(m), tono, tono * 3.2)[:m] * env(m, .0008, .012)
    return p / (np.max(np.abs(p)) + 1e-9)


def aplauso():
    n = int(SR * 4.0)
    x = np.zeros(n)
    # Cada uno con su periodo, que cabe un numero entero de veces en los 4 s: el bucle empalma.
    for veces, tono, vol, desfase in ((14, 900, 1.0, .00), (16, 1200, .8, .07), (13, 1050, .9, .13), (18, 1500, .6, .04)):
        periodo = 4.0 / veces
        for i in range(veces):
            cuando = (i * periodo + desfase + rng.uniform(-.012, .012)) % 3.9
            poner(x, palmada(tono * rng.uniform(.93, 1.07)), cuando, vol * rng.uniform(.8, 1))
    # El eco corto del reservado: paredes de papel.
    cola = filtro(ruido(n), 500, 2500, circular=True)
    x += np.abs(np.convolve(x, np.ones(600) / 600, 'same')) * cola / np.max(np.abs(cola)) * .5
    return x


if __name__ == '__main__':
    guardar('restaurante', restaurante(), .3)
    guardar('aplauso', aplauso(), .6)
    print('restaurante.wav, aplauso.wav')
