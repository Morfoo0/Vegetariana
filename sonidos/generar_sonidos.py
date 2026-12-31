# Sonidos de la escena 1.2 (la nevera), hechos con codigo: nada grabado, nada de terceros.
# Uso:  python generar_sonidos.py     -> escribe los .wav en esta misma carpeta.
# Mono, 44100 Hz, 16 bits. La semilla es fija: siempre salen los mismos archivos.
import os
import wave

import numpy as np

SR = 44100
AQUI = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(1204)
rng2 = np.random.default_rng(1205)      # ruido anadido despues: asi los demas sonidos no cambian


def t(seg):
    return np.arange(int(SR * seg)) / SR


def ruido(n):
    return rng.standard_normal(n)


def filtro(x, grave, agudo, circular=False):
    """Pasa banda en frecuencia. Con circular=True el resultado empalma consigo mismo (bucles)."""
    if not circular:                       # margen para que el filtro no doble el final sobre el principio
        x = np.concatenate([x, np.zeros(SR // 4)])
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (grave / np.maximum(f, 1e-6)) ** 4) / (1 + (f / agudo) ** 4)
    y = np.fft.irfft(np.fft.rfft(x) * g, len(x))
    return y if circular else y[:len(y) - SR // 4]


def env(n, ataque, caida):
    """Sube en 'ataque' segundos y cae exponencialmente con constante 'caida'."""
    x = np.arange(n) / SR
    return np.minimum(x / max(ataque, 1e-4), 1) * np.exp(-x / caida)


def poner(pista, sonido, seg, vol=1.0):
    i = int(seg * SR)
    j = min(len(pista), i + len(sonido))
    pista[i:j] += sonido[:j - i] * vol


def bordes(x, seg=0.005):
    n = int(seg * SR)
    x = x.copy()
    x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    return x


def guardar(nombre, x, pico):
    x = x / np.max(np.abs(x)) * pico
    with wave.open(os.path.join(AQUI, nombre + '.wav'), 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype('<i2').tobytes())
    print('%-18s %5.2f s' % (nombre + '.wav', len(x) / SR))


# --- Zumbido de la nevera: bucle de 4 s que empalma sin salto -------------------------------
def nevera_zumbido():
    x = t(4.0)
    # El compresor: 50 Hz y sus armonicos (ciclos enteros en 4 s, para que el bucle empalme).
    z = np.sin(2 * np.pi * 50 * x) + .55 * np.sin(2 * np.pi * 100 * x + .7)
    # Lo que se oye en altavoces pequenos: los armonicos de 150 a 600 Hz, cada uno con su fase y un batido lento.
    medios = ((150, .50, 1.9, .5), (200, .42, .3, .75), (250, .34, 2.6, .25), (300, .30, 1.1, 1.0), (350, .24, 4.0, .5),
              (400, .20, .9, 1.25), (450, .15, 3.3, .75), (500, .12, 5.1, .25), (550, .09, 2.2, 1.5), (600, .07, .6, 1.0))
    for frec, amp, fase, batido in medios:
        z += 1.4 * amp * np.sin(2 * np.pi * frec * x + fase) * (1 + .25 * np.sin(2 * np.pi * batido * x + fase))
    z *= 1 + .06 * np.sin(2 * np.pi * .5 * x)
    # El aire del ventilador y el siseo del gas: ruido filtrado de forma circular.
    aire = filtro(ruido(len(x)), 250, 2200, circular=True)
    siseo = filtro(rng2.standard_normal(len(x)), 2500, 7000, circular=True)
    z += .55 * aire / np.std(aire) * .35 + .12 * siseo / np.std(siseo) * (1 + .3 * np.sin(2 * np.pi * .25 * x))
    return z


# --- Una gota que cae en un charco ----------------------------------------------------------
def gota():
    n = int(SR * .45)
    x = np.arange(n) / SR
    f = 700 + 1500 * (1 - np.exp(-x / .025))              # la burbuja sube de tono al cerrarse
    g = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .05)
    g += .25 * filtro(ruido(n), 2500, 8000) / .3 * env(n, .0005, .006)    # el golpe en la superficie
    eco = np.zeros(n)
    poner(eco, g, .09, .18)                                # la cocina vacia
    return g + eco


# --- Respiracion: una inspiracion y una espiracion, despacio --------------------------------
def respiracion():
    n = int(SR * 4.2)
    x = np.arange(n) / SR
    dentro = np.clip(np.sin(np.pi * (x - .1) / 1.3), 0, 1) ** 1.5 * (x < 1.4)
    fuera = np.clip(np.sin(np.pi * (x - 1.9) / 1.9), 0, 1) ** 1.2 * (x > 1.9) * (x < 3.8)
    r = filtro(ruido(n), 900, 3200) * dentro * .7 + filtro(ruido(n), 350, 1500) * fuera
    return bordes(r)


# --- Tarareo: una voz de mujer, boca cerrada, una melodia nuestra de cinco notas ------------
def tarareo():
    notas = [(293.66, .9), (349.23, .6), (392.00, 1.1), (349.23, .6), (293.66, .7), (261.63, 1.5)]
    pista = np.zeros(int(SR * 6.2))
    inicio = .1
    for frec, dur in notas:
        n = int(SR * (dur + .25))
        x = np.arange(n) / SR
        vibrato = 1 + .006 * np.sin(2 * np.pi * 5.2 * x) * np.minimum(x / .4, 1)
        fase = 2 * np.pi * np.cumsum(frec * vibrato) / SR
        voz = sum(a * np.sin(k * fase) for k, a in ((1, 1), (2, .32), (3, .1), (4, .04)))
        voz *= np.minimum(x / .12, 1) * np.minimum((n / SR - x) / .25, 1)
        poner(pista, voz, inicio)
        inicio += dur
    pista += .02 * filtro(ruido(len(pista)), 1500, 5000) / .3 * (np.abs(pista) > .05)   # un poco de aire
    return bordes(filtro(pista, 120, 1400), .02)


# --- Pasos -----------------------------------------------------------------------------------
def paso_zapatilla(tono):
    n = int(SR * .22)
    x = np.arange(n) / SR
    p = np.sin(2 * np.pi * tono * x) * env(n, .003, .035)                       # el talon
    p += .5 * filtro(ruido(n), 300, 1800) / .2 * env(n, .004, .03)              # la suela
    suela = np.zeros(n)
    poner(suela, .3 * filtro(ruido(n), 800, 2600)[:n // 3] / .2 * env(n // 3, .01, .02), .07)   # la punta
    return p + suela


def pasos_el():
    pista = np.zeros(int(SR * 1.2))
    poner(pista, paso_zapatilla(85), .02)
    poner(pista, paso_zapatilla(95), .62, .9)
    return pista


def paso_descalzo():
    n = int(SR * .2)
    p = filtro(ruido(n), 250, 1300) / .2 * env(n, .012, .028)                   # la planta, blanda
    p += .25 * np.sin(2 * np.pi * 70 * np.arange(n) / SR) * env(n, .01, .03)
    despegue = np.zeros(n)
    poner(despegue, .12 * filtro(ruido(n // 4), 2000, 6000) / .3 * env(n // 4, .01, .012), .12)  # la piel se despega
    return p + despegue


def pasos_ella():
    pista = np.zeros(int(SR * 1.6))
    poner(pista, paso_descalzo(), .02)
    poner(pista, paso_descalzo(), .82, .85)
    return pista


# --- Puerta que se cierra: un quejido corto de bisagra, el golpe y el resbalon --------------
def puerta():
    pista = np.zeros(int(SR * 1.1))
    n = int(SR * .35)
    x = np.arange(n) / SR
    f = 420 + 90 * np.sin(2 * np.pi * 3 * x) + 60 * x
    bisagra = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * x / .35) ** 2
    poner(pista, filtro(bisagra, 500, 2200) * .25, .0)
    m = int(SR * .5)
    y = np.arange(m) / SR
    golpe = np.sin(2 * np.pi * 62 * y) * env(m, .002, .09) + .6 * filtro(ruido(m), 120, 700) / .15 * env(m, .002, .05)
    poner(pista, golpe, .38)
    clic = filtro(ruido(m // 8), 1800, 6000) / .3 * env(m // 8, .0005, .008)
    poner(pista, clic, .47, .5)
    return pista


# --- El reloj de la cocina: bucle de un segundo, tic y un tac mas flojo ---------------------
def reloj_tic():
    pista = np.zeros(SR)
    n = int(SR * .06)
    x = np.arange(n) / SR
    tic = (np.sin(2 * np.pi * 3100 * x) + .5 * np.sin(2 * np.pi * 5200 * x)) * env(n, .0005, .006)
    poner(pista, tic, .01)
    poner(pista, tic, .51, .55)
    return pista


# --- Corte seco: el zumbido se interrumpe de golpe y queda silencio -------------------------
def corte_seco():
    pista = np.zeros(int(SR * 1.6))
    z = nevera_zumbido()[:int(SR * .3)]
    z = z / np.max(np.abs(z))
    z[:int(SR * .02)] *= np.linspace(0, 1, int(SR * .02))
    poner(pista, z, 0)
    n = int(SR * .03)
    chasquido = filtro(ruido(n), 400, 5000) / .3 * env(n, .0003, .004)          # el rele al saltar
    poner(pista, chasquido, .3, 1.4)
    # La carcasa resuena un instante al pararse el motor: se oye aunque el altavoz no de graves.
    m = int(SR * .18)
    y = np.arange(m) / SR
    poner(pista, (np.sin(2 * np.pi * 320 * y) + .6 * np.sin(2 * np.pi * 510 * y)) * env(m, .001, .03), .3, .5)
    return pista


if __name__ == '__main__':
    guardar('nevera_zumbido', nevera_zumbido(), .35)
    guardar('gota', gota(), .7)
    guardar('respiracion', respiracion(), .45)
    guardar('tarareo', tarareo(), .5)
    guardar('pasos_el', pasos_el(), .55)
    guardar('pasos_ella', pasos_ella(), .35)
    guardar('puerta', puerta(), .8)
    guardar('reloj_tic', reloj_tic(), .3)
    guardar('corte_seco', corte_seco(), .7)
