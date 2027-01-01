# Sonidos de las escenas 1.4 (la manana de la carne) y 1.5 (pesadilla: la cara), hechos con codigo:
# nada grabado, nada de terceros.
# Uso:  python generar_sonidos_1_4.py     -> escribe los .wav en esta misma carpeta.
# Mono, 44100 Hz, 16 bits, semilla fija. La energia, entre 250 y 5000 Hz, para altavoces pequenos.
import numpy as np

from generar_sonidos import SR, t, filtro, env, poner, bordes, guardar

rng = np.random.default_rng(1404)


def ruido(n):
    return rng.standard_normal(n)


def norm(x):
    return x / (np.max(np.abs(x)) + 1e-9)


def granos(n, por_segundo, caida):
    g = (rng.random(n) < por_segundo / SR) * rng.uniform(.3, 1, n)
    k = np.exp(-np.arange(int(SR * caida * 6)) / (SR * caida))
    return np.convolve(g, k)[:n]


# --- El telefono: dos timbrazos y una pausa. Bucle de 3 s -----------------------------------
def timbrazo(seg):
    x = t(seg)
    n = len(x)
    # Dos tonos que se alternan veinte veces por segundo: un inalambrico barato.
    alterna = (np.sin(2 * np.pi * 20 * x) > 0)
    tono = np.where(alterna, np.sin(2 * np.pi * 1320 * x), np.sin(2 * np.pi * 1060 * x))
    tono += .35 * np.where(alterna, np.sin(2 * np.pi * 2640 * x), np.sin(2 * np.pi * 2120 * x))
    return bordes(tono * np.minimum(1, (seg - x) / .02), .004)


def telefono():
    pista = np.zeros(int(SR * 3.0))
    poner(pista, timbrazo(.42), .05)
    poner(pista, timbrazo(.42), .62)
    return pista


# --- El ascensor: llega, suena la campana y se abren las puertas ----------------------------
def ascensor():
    pista = np.zeros(int(SR * 3.2))
    n = int(SR * 1.1)
    x = np.arange(n) / SR
    motor = norm(filtro(ruido(n), 260, 900)) * np.minimum(x / .2, 1) * np.minimum((1.1 - x) / .35, 1) * .35
    poner(pista, motor, 0)
    m = int(SR * 1.2)
    y = np.arange(m) / SR
    campana = (np.sin(2 * np.pi * 1568 * y) + .5 * np.sin(2 * np.pi * 3136 * y) + .25 * np.sin(2 * np.pi * 4704 * y)) * env(m, .002, .28)
    poner(pista, campana, 1.0, .8)
    k = int(SR * 1.3)
    z = np.arange(k) / SR
    puertas = norm(filtro(ruido(k), 400, 2600)) * np.minimum(z / .08, 1) * np.minimum((1.3 - z) / .25, 1) * .4
    rodillo = np.sin(2 * np.pi * (340 - 90 * z / 1.3) * z) * np.minimum(z / .1, 1) * np.minimum((1.3 - z) / .3, 1) * .12
    poner(pista, puertas + rodillo, 1.6)
    tope = norm(filtro(ruido(int(SR * .12)), 300, 1800)) * env(int(SR * .12), .002, .025)
    poner(pista, tope, 2.88, .6)
    return pista


# --- El maletin: los dos cierres ------------------------------------------------------------
def cierre():
    n = int(SR * .16)
    x = np.arange(n) / SR
    clic = norm(filtro(ruido(n), 1800, 6000)) * env(n, .0006, .006)
    muelle = np.sin(2 * np.pi * 2300 * x) * env(n, .001, .02) * .4
    caja = np.sin(2 * np.pi * 380 * x) * env(n, .002, .03) * .3        # el cuerpo del maletin
    return clic + muelle + caja


def maletin():
    pista = np.zeros(int(SR * 1.5))
    poner(pista, cierre(), .05)
    poner(pista, cierre(), .36, .9)
    n = int(SR * .5)
    x = np.arange(n) / SR
    tapa = norm(filtro(ruido(n), 350, 1600)) * np.minimum(x / .15, 1) * np.minimum((.5 - x) / .2, 1) * .22   # la tapa, que sube
    poner(pista, tapa, .78)
    return pista


# --- La oficina: el tubo del techo y teclas, lejos. Bucle de 5 s ----------------------------
def oficina():
    x = t(5.0)
    n = len(x)
    tubo = .5 * np.sin(2 * np.pi * 100 * x) + .3 * np.sin(2 * np.pi * 300 * x + 1) + .22 * np.sin(2 * np.pi * 500 * x + 2) + .12 * np.sin(2 * np.pi * 700 * x)
    tubo *= 1 + .08 * np.sin(2 * np.pi * .4 * x)
    aire = norm(filtro(ruido(n), 300, 1800, circular=True)) * .5
    pista = tubo * .35 + aire
    tecla_n = int(SR * .03)
    for _ in range(46):                 # nadie habla: solo teclas
        tecla = norm(filtro(ruido(tecla_n), 1500, 4500)) * env(tecla_n, .0008, .005)
        poner(pista, tecla, rng.uniform(.05, 4.9), rng.uniform(.12, .4))
    return pista


# --- El marido, cenando solo: mastica despacio y con la boca cerrada; los palillos dan en el cuenco ----
def bocado_el(fuerza):
    n = int(SR * .38)
    x = np.arange(n) / SR
    blando = norm(filtro(ruido(n), 260, 1500)) * env(n, .04, .07)
    mandibula = np.sin(2 * np.pi * (190 - 40 * x / .38) * x) * env(n, .025, .05) * .45
    return (blando + mandibula) * fuerza


def palillos():
    n = int(SR * .3)
    x = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2480 * x) + .5 * np.sin(2 * np.pi * 4130 * x)) * env(n, .0008, .05)


def masticar_el():
    pista = np.zeros(int(SR * 3.6))
    poner(pista, palillos(), .04, .5)
    for seg, fuerza in ((.42, 1.0), (.98, .9), (1.54, .95), (2.1, .85), (2.66, .7)):       # el si lleva compas
        poner(pista, bocado_el(fuerza), seg)
    poner(pista, palillos(), 3.2, .35)
    return pista


if __name__ == '__main__':
    guardar('telefono', telefono(), .45)
    guardar('ascensor', ascensor(), .55)
    guardar('maletin', maletin(), .6)
    guardar('oficina', oficina(), .3)
    guardar('masticar_el', masticar_el(), .5)
