# Sonidos de la escena 1.3 (pesadilla: el granero), hechos con codigo: nada grabado, nada de terceros.
# Uso:  python generar_sonidos_1_3.py     -> escribe los .wav en esta misma carpeta.
# Mono, 44100 Hz, 16 bits, semilla fija. Todos llevan su energia entre 250 y 5000 Hz,
# para que se oigan en altavoces pequenos; lo grave solo acompana.
import numpy as np

from generar_sonidos import SR, t, filtro, env, poner, bordes, guardar

rng = np.random.default_rng(1303)


def ruido(n):
    return rng.standard_normal(n)


def norm(x):
    return x / (np.max(np.abs(x)) + 1e-9)


def eco(x, retardos, cola=0.0):
    """Reflexiones sueltas: (segundos, volumen). 'cola' alarga la pista."""
    y = np.concatenate([x, np.zeros(int(SR * cola))])
    base = y.copy()
    for seg, vol in retardos:
        poner(y, base, seg, vol)
    return y


def granos(n, por_segundo, caida):
    """Chasquidos al azar: la base de la nieve, de la bolsa y de lo pegajoso."""
    g = (rng.random(n) < por_segundo / SR) * rng.uniform(.3, 1, n)
    k = np.exp(-np.arange(int(SR * caida * 6)) / (SR * caida))
    return np.convolve(g, k)[:n]


# --- Pasos en la nieve: la costra cruje y cede ----------------------------------------------
def paso_nieve():
    n = int(SR * .34)
    cruje = filtro(ruido(n), 700, 5200) * granos(n, 900, .0015) * env(n, .015, .075)
    cede = filtro(ruido(n), 300, 1500) * env(n, .03, .06) * .5
    hondo = np.sin(2 * np.pi * 150 * np.arange(n) / SR) * env(n, .01, .03) * .08
    return norm(cruje) + norm(cede) * .45 + hondo


def pasos_nieve():
    pista = np.zeros(int(SR * 1.5))
    poner(pista, paso_nieve(), .03)
    poner(pista, paso_nieve(), .78, .88)
    return pista


# --- Pasos mojados: detras, cuando intenta volver -------------------------------------------
def paso_mojado():
    n = int(SR * .36)
    x = np.arange(n) / SR
    chof = filtro(ruido(n), 350, 2600) * env(n, .012, .05)
    f = 620 - 300 * np.minimum(x / .12, 1)                        # el charco que se hunde
    glup = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .01, .045) * .5
    suelta = np.zeros(n)                                          # el pie que se despega
    m = n // 5
    poner(suelta, norm(filtro(ruido(m), 1400, 5200) * granos(m, 500, .002) * env(m, .01, .02)), .17, .55)
    return norm(chof) + glup + suelta


def pasos_mojados():
    pista = np.zeros(int(SR * 1.6))
    poner(pista, paso_mojado(), .03)
    poner(pista, paso_mojado(), .8, .9)
    return eco(pista, [(.07, .22)])


# --- El goteo, en cuatro distancias ---------------------------------------------------------
def gota(tono, brillo):
    n = int(SR * .5)
    x = np.arange(n) / SR
    f = tono + tono * 1.9 * (1 - np.exp(-x / .028))
    g = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .055)
    g += brillo * norm(filtro(ruido(n), 2200, 7500) * env(n, .0005, .007))
    return g


def goteo(distancia):
    """1 lejos, 2 dentro, 3 cerca, 4 encima. De lejos se oye sobre todo el eco; encima, el golpe."""
    if distancia == 1:
        g = filtro(gota(620, .05), 350, 1700)
        return eco(g, [(.11, .7), (.23, .5), (.37, .34), (.55, .2), (.8, .1)], 1.2)
    if distancia == 2:
        g = filtro(gota(680, .15), 300, 3200)
        return eco(g, [(.09, .42), (.2, .24), (.36, .1)], .8)
    if distancia == 3:
        g = gota(720, .3)
        return eco(g, [(.07, .2), (.16, .07)], .4)
    g = gota(560, .5)                                             # encima: seca, con cuerpo, y salpica
    n = len(g)
    g += .6 * np.sin(2 * np.pi * 300 * np.arange(n) / SR) * env(n, .001, .03)
    salpica = np.zeros(n)
    for seg, vol in ((.06, .3), (.1, .2), (.15, .12)):
        poner(salpica, gota(1100 + seg * 4000, .4)[:n // 3], seg, vol)
    return np.concatenate([g + salpica, np.zeros(int(SR * .2))])


# --- El roce humedo de la carne al apartarla ------------------------------------------------
def roce_carne():
    n = int(SR * .95)
    x = np.arange(n) / SR
    forma = np.sin(np.pi * np.clip(x / .7, 0, 1)) ** 1.4
    pega = .55 + .45 * norm(filtro(ruido(n), 6, 28))              # se agarra y suelta
    roce = norm(filtro(ruido(n), 300, 2800)) * forma * np.clip(pega, 0, 1)
    golpe = (np.sin(2 * np.pi * 210 * x) * .5 + norm(filtro(ruido(n), 250, 900))) * env(n, .008, .05) * .7      # el peso al tocarla
    suelta = np.zeros(n)
    m = int(SR * .12)
    poner(suelta, norm(filtro(ruido(m), 1200, 4500) * granos(m, 260, .003)) * env(m, .01, .04), .68, .4)
    cadena = np.zeros(n)                                          # el gancho, arriba
    k = int(SR * .2)
    y = np.arange(k) / SR
    poner(cadena, (np.sin(2 * np.pi * 2350 * y) + .6 * np.sin(2 * np.pi * 3710 * y)) * env(k, .001, .035), .1, .1)
    return bordes(roce + golpe + suelta + cadena)


# --- El vaho del granero: bucle de 5 s. Aire caliente que respira ---------------------------
def vaho_granero():
    x = t(5.0)
    n = len(x)
    aire = norm(filtro(ruido(n), 260, 1500, circular=True))
    sopla = norm(filtro(ruido(n), 1200, 4200, circular=True))
    pulso = .62 + .38 * np.sin(2 * np.pi * .4 * x - 1.2)          # dos alientos por vuelta
    z = aire * pulso + .3 * sopla * (.5 + .5 * np.sin(2 * np.pi * .4 * x + .6))
    z += .16 * np.sin(2 * np.pi * 220 * x) * (1 + .3 * np.sin(2 * np.pi * .2 * x)) + .1 * np.sin(2 * np.pi * 330.2 * x)   # las tablas
    return z


# --- Masticar: muy cerca, sin exagerar ------------------------------------------------------
def bocado(fuerza):
    n = int(SR * .3)
    x = np.arange(n) / SR
    blando = norm(filtro(ruido(n), 320, 2000)) * env(n, .03, .055)
    mandibula = np.sin(2 * np.pi * (260 - 60 * x / .3) * x) * env(n, .02, .04) * .35
    saliva = np.zeros(n)
    for _ in range(3):
        m = int(SR * .012)
        poner(saliva, norm(filtro(ruido(m), 1800, 5000)) * env(m, .0008, .003), rng.uniform(.05, .22), rng.uniform(.12, .3))
    return (blando + mandibula + saliva) * fuerza


def masticar():
    pista = np.zeros(int(SR * 2.6))
    for seg, fuerza in ((.08, 1.0), (.62, .8), (1.12, .95), (1.74, .7), (2.16, .55)):      # no lleva compas
        poner(pista, bocado(fuerza), seg)
    return pista


# --- Risas lejanas: tres o cuatro personas en el claro --------------------------------------
def risa(tono, silabas, ritmo, caida):
    n = int(SR * (silabas / ritmo + .3))
    x = np.arange(n) / SR
    f = tono * (1 - caida * x / (n / SR)) * (1 + .02 * np.sin(2 * np.pi * 6 * x))
    fase = 2 * np.pi * np.cumsum(f) / SR
    voz = sum(np.sin(k * fase) / k ** .8 for k in range(1, 9))
    boca = filtro(voz, 600, 1500) + .5 * filtro(voz, 2000, 3100)          # una «a» abierta
    golpes = np.clip(np.sin(2 * np.pi * ritmo * x - 1.2), 0, 1) ** 1.6 * (x < silabas / ritmo)
    aire = .2 * norm(filtro(ruido(n), 1500, 4000)) * golpes
    return (norm(boca) * golpes + aire) * np.exp(-x / (n / SR) * 1.3)


def risas_lejanas():
    pista = np.zeros(int(SR * 5.0))
    for seg, tono, sil, ritmo, caida, vol in ((.2, 330, 6, 5.4, .25, .8), (.55, 190, 5, 4.6, .2, .7), (1.5, 520, 7, 6.2, .3, .6),
                                              (2.4, 300, 4, 5.0, .2, .65), (2.7, 210, 6, 4.8, .25, .7), (3.4, 480, 5, 6.0, .3, .45)):
        poner(pista, risa(tono, sil, ritmo, caida), seg, vol)
    lejos = filtro(pista, 450, 2600)                                      # la distancia se come graves y agudos
    return bordes(eco(lejos, [(.13, .35), (.29, .22), (.47, .12)]), .05)


# --- La bolsa de plastico -------------------------------------------------------------------
def bolsa_plastico():
    n = int(SR * 1.5)
    x = np.arange(n) / SR
    gesto = np.clip(np.sin(np.pi * x / .55), 0, 1) ** .8 * (x < .55) + .8 * np.clip(np.sin(np.pi * (x - .7) / .6), 0, 1) * (x > .7) * (x < 1.3)
    cruje = norm(filtro(ruido(n), 1500, 9000) * granos(n, 1400, .0007))
    cuerpo = norm(filtro(ruido(n), 700, 3200) * granos(n, 500, .002))     # lo que llega a un altavoz pequeno
    return bordes((cruje + .7 * cuerpo) * gesto)


if __name__ == '__main__':
    guardar('pasos_nieve', pasos_nieve(), .6)
    guardar('pasos_mojados', pasos_mojados(), .6)
    for d, pico in ((1, .3), (2, .45), (3, .65), (4, .85)):
        guardar('goteo_%d' % d, goteo(d), pico)
    guardar('roce_carne', roce_carne(), .6)
    guardar('vaho_granero', vaho_granero(), .4)
    guardar('masticar', masticar(), .5)
    guardar('risas_lejanas', risas_lejanas(), .4)
    guardar('bolsa_plastico', bolsa_plastico(), .55)
