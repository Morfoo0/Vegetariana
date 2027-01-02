# Sonidos de la 1.2 (la nevera)

Los genera `generar_sonidos.py` (Python con numpy; semilla fija, siempre salen iguales). WAV mono, 44100 Hz, 16 bits.

| Archivo | Qué es | Dura | Bucle |
|---|---|---|---|
| `nevera_zumbido.wav` | El compresor de la nevera, con el aire del ventilador | 4,0 s | Sí, empalma sin salto |
| `reloj_tic.wav` | Tic y tac del reloj de la cocina | 1,0 s | Sí |
| `gota.wav` | Una gota que cae en un charco | 0,45 s | No |
| `respiracion.wav` | Una inspiración y una espiración, despacio | 4,2 s | No (se puede repetir) |
| `tarareo.wav` | Ella tararea con la boca cerrada; seis notas, melodía nuestra | 6,2 s | No (se puede repetir) |
| `pasos_el.wav` | Dos pasos de él, en zapatillas | 1,2 s | Sí, mientras camina |
| `pasos_ella.wav` | Dos pasos de ella, descalza | 1,6 s | Sí, mientras camina |
| `puerta.wav` | Bisagra, golpe y resbalón de una puerta que se cierra | 1,1 s | No |
| `corte_seco.wav` | El zumbido se interrumpe con un chasquido y queda silencio | 1,6 s | No |

## Qué suena en cada momento

### Dormitorio, primera vez (M19)
- `reloj_tic` muy bajo: el despertador.
- Nada más. Su lado de la cama está frío.

### Pasillo (M20 la primera vez)
- `pasos_el` mientras camina.
- `puerta` cuando la puerta del dormitorio se cierra a su espalda.
- `nevera_zumbido` muy bajo, desde la cocina. Sube al acercarse a la puerta.

### Cocina, al entrar (todas las veces)
- `nevera_zumbido` en bucle, a volumen normal. Sustituye a «(Nada. El zumbido de la nevera.)».
- `reloj_tic` en bucle, bajo.
- `pasos_el` mientras camina hasta su sitio.
- `respiracion` de ella, muy baja, repetida mientras él tiene el control.

### La voz interviene y la decisión
- Siguen `nevera_zumbido` y `reloj_tic`. La voz no lleva ningún sonido propio.

### Llevarla a la cama
- `pasos_el` y `pasos_ella` a la vez, hasta la puerta.
- Al corte, el zumbido se apaga con el fundido (sin `corte_seco`: aquí parece que ha salido bien).

### Desayuno
- `tarareo` repetido desde que empieza. Sustituye a «(Ella tararea.)».
- Sin zumbido ni reloj: es de día y todo parece normal.
- Con la segunda cucharada, cuando sale el hilo: el `tarareo` se interrumpe a mitad de nota.
- Cuando el reloj marca las cuatro: `reloj_tic`, solo, más alto que antes.
- Al girar ella la cabeza: `corte_seco`.

### Sacudirla
- `pasos_el` hasta ella. Sigue `nevera_zumbido`.
- En el último fotograma del giro: `corte_seco` y negro.

### No elegir, primera vez (se apaga la luz)
- `corte_seco` al quedarse a oscuras: el zumbido y el reloj paran con él.
- `respiracion`, a volumen normal. Sustituye a «(La respiración de ella.)».
- Después de M27, `respiracion` otra vez, más alta y más cerca. Sustituye a «(La respiración, ahora detrás de él.)».

### Llamarla por su nombre
- Siguen `nevera_zumbido` y `reloj_tic`. Nada nuevo: lo que cambia es de dónde sale la voz de ella.

### Volver a la cama
- `pasos_el` hasta la puerta.
- Dormitorio: `reloj_tic` muy bajo. Al aparecer la mancha, `gota`, una sola.

### No elegir, segunda vez (la nevera se abre más)
- `puerta` muy baja (solo el quejido de la bisagra) al abrirse más la nevera.
- `gota`, tres veces, una por cada gota que cae. Sustituye a «(Algo gotea.)».
- El zumbido sube un poco al quedar la nevera más abierta.

### Lo que ocurre
- Siguen `nevera_zumbido` y `reloj_tic`.
- `pasos_ella` mientras pasa a su lado y sale por la puerta.
- Tras M40, el fundido a negro se lleva el zumbido y el reloj a la vez.

## Para conectarlos

Cuando estén importados en AGS, dime con qué nombre quedó cada clip. Entonces los conecto en `room5` a `room8` y en `Interfaz.asc`, y quito las acotaciones escritas de `Textos.asc`.

---

# Sonidos de la escena 1.3 (pesadilla: el granero)

Salen de `generar_sonidos_1_3.py`. Mismo formato: mono, 44100 Hz, 16 bits, semilla fija. Todos llevan la energía entre 250 y 5000 Hz, para que se oigan en altavoces pequeños.

| Archivo | Dura | Qué es |
|---|---|---|
| `pasos_nieve.wav` | 1,5 s | Dos pasos descalzos en la nieve: la costra cruje y cede |
| `pasos_mojados.wav` | 1,6 s | Dos pasos en un charco, con el pie que se despega |
| `goteo_1.wav` | 1,7 s | Una gota, lejos: casi todo eco |
| `goteo_2.wav` | 1,3 s | Una gota, dentro del granero |
| `goteo_3.wav` | 0,9 s | Una gota, cerca |
| `goteo_4.wav` | 0,7 s | Una gota, encima: seca, con cuerpo, y salpica |
| `roce_carne.wav` | 0,95 s | El peso de la pieza, el roce húmedo y el gancho arriba |
| `vaho_granero.wav` | 5,0 s | Bucle. Aire caliente que respira |
| `masticar.wav` | 2,6 s | Cinco bocados sin compás, muy cerca. Empieza y acaba en silencio: se puede repetir |
| `risas_lejanas.wav` | 5,0 s | Varias personas riendo, lejos |
| `bolsa_plastico.wav` | 1,5 s | Dos gestos con una bolsa de plástico |

## Qué suena en cada momento

- **Al avanzar, pasos 1 a 4 (bosque):** `pasos_nieve`, una vez por avance.
- **Al avanzar, pasos 5 a 10 (granero):** `pasos_ella` de la 1.2 (descalza sobre madera).
- **Si se para:** el goteo, una gota cada dos segundos más o menos. Nivel 1 `goteo_1`, nivel 2 `goteo_2`, nivel 3 `goteo_3`, nivel 4 `goteo_4`. Sustituye a «(Algo gotea, detrás.)», «(El goteo, más cerca.)» y «(El goteo, encima.)».
- **Si intenta retroceder:** `pasos_mojados`. Sustituye a «(Pasos mojados. El camino no se mueve.)».
- **Paso 4, la puerta:** silencio, solo los pasos.
- **Paso 5, entra:** empieza `vaho_granero` en bucle y `goteo_2` suelto. Sustituye a «(Gotea. Muy cerca.)».
- **Pasos 6 a 10, cada pieza:** `roce_carne` al apartarla. En la segunda suena otra vez cuando vuelve a su sitio; en la tercera, más alto, mientras tapa la pantalla.
- **Paso 10:** entra `masticar`, bajo, en bucle. Sustituye a «(Alguien mastica.)».
- **Paso 11, el claro:** corta `vaho_granero`. `risas_lejanas` en bucle; `masticar` sigue debajo. Sustituye a «(Risas.)».
- **Pasos 12 y 13:** siguen las risas y `masticar`.
- **Paso 14:** las risas se cortan en seco; queda `masticar`, más alto. Sustituye a «(Las risas paran. Alguien mastica.)».
- **Corte a negro:** `masticar` sigue un momento («(Sigue masticando.)») y después `bolsa_plastico` («(El roce de una bolsa de plástico.)»), que ya es la mañana de la 1.4.

---

# Sonidos de la escena 1.1 (una esposa sin nada especial)

No lleva archivos nuevos: usa cuatro de la 1.2. Ya están conectados en `room10`.

| Archivo | De dónde viene | Cómo suena aquí |
|---|---|---|
| `nevera_zumbido.wav` | 1.2 | Bucle, muy bajo: la nevera está cerrada |
| `reloj_tic.wav` | 1.2 | Bucle, bajo |
| `pasos_el.wav` | 1.2 | Mientras él camina |
| `gota.wav` | 1.2 | Una sola, al final, ya a oscuras |

## Qué suena en cada momento

- **Al entrar:** `nevera_zumbido` muy bajo y `reloj_tic` bajo. Los dos siguen toda la escena.
- **Cuando él camina** (al entrar, con cada clic en el suelo y al ir hacia algo): `pasos_el`, a volumen medio.
- **Usar la nevera:** al abrirse, `nevera_zumbido` sube de muy bajo a medio. Al cerrarla (después de M9), vuelve a muy bajo.
- **Tomar la camisa:** `pasos_el` hasta la puerta y de vuelta; mientras está en el dormitorio, solo nevera y reloj.
- **Apagar la luz:** `reloj_tic` baja a muy bajo con el negro. Después de V1 y M18, `nevera_zumbido` sube a volumen normal; pasan dos segundos y cae `gota`, una sola. Dos segundos más y todo se apaga con un fundido. Empieza la 1.2.
- Ella friega sin sonido propio: no hay agua ni platos. Si quieres oír el grifo, hay que generarlo.

---

# Sonidos de las escenas 1.4 (la mañana de la carne) y 1.5 (pesadilla: la cara)

Los nuevos salen de `generar_sonidos_1_4.py`. Mismo formato: mono, 44100 Hz, 16 bits, semilla fija. **Faltan por importar**: hasta entonces, cada uno tiene su acotación escrita en pantalla.

| Archivo | Dura | Bucle | Qué es | Acotación que sustituye |
|---|---|---|---|---|
| `telefono.wav` | 3,0 s | Sí | Dos timbrazos de inalámbrico y una pausa | «(Suena el teléfono.)» |
| `oficina.wav` | 5,0 s | Sí | El tubo de luz del techo y teclas, lejos. Nadie habla | «(Un tubo de luz. Teclas.)» |
| `maletin.wav` | 1,5 s | No | Los dos cierres y la tapa que sube | «(Los cierres del maletín.)» |
| `ascensor.wav` | 3,2 s | No | El motor llega, la campana y las puertas que se abren | «(La campana del ascensor. Las puertas.)» |
| `masticar_el.wav` | 3,6 s | Sí | Él, cenando solo: mastica despacio, con compás, y los palillos dan en el cuenco | «(Ya no mastica ella. Mastica él, despacio, solo.)» |

Nombres que espero al importarlos (tipo «Ambient Sound», como los demás): `aTelefono`, `aOficina`, `aMaletin`, `aAscensor`, `aMasticar_el`.

## 1.4: qué suena en cada momento

- **Toda la escena, en la cocina:** `nevera_zumbido` bajo (la nevera está abierta) y `reloj_tic` muy bajo. `pasos_el` cuando él camina.
- **Tomar la carne (M48):** `bolsa_plastico`, bajo: ella sigue con el paquete siguiente.
- **Con la camisa puesta, a los dos segundos y medio:** `telefono`, en bucle, hasta que conteste. Si intenta salir sin contestar, sigue sonando.
- **Al contestar «Mi mujer no se encuentra bien.»:** `bolsa_plastico`: ella ata otra bolsa.
- **La voz y la decisión:** siguen nevera y reloj. Nada más.
- **Devolver la carne:** `bolsa_plastico` cuando le quita las bolsas. En la cocina recogida, solo nevera y reloj. Corte: `oficina` en bucle. Tras M58, `maletin`. Con el maletín abierto, `gota` tres veces. Después `telefono` y J3. Corte a negro: se calla todo.
- **Ayudarla:** `tarareo` de la 1.2, bajo, en bucle, desde que él se arrodilla. `bolsa_plastico` bajo con cada nudo. Cuando algo empuja desde dentro, `bolsa_plastico` muy bajo, una vez. El tarareo no se interrumpe hasta el corte.
- **No elegir:** `pasos_el` hasta la puerta y `puerta`. En el rellano, silencio. Luego `ascensor`: al acabar de sonar las puertas, se ve lo que hay dentro.
- **La repetición:** nevera y reloj, como al principio. Al irse, `pasos_el`, `puerta`, y un fundido se lleva lo demás.

## 1.5: qué suena en cada momento

- **Pasos dobles:** cada avance suena una vez (`pasos_nieve` en los pasos 1 y 2, `pasos_ella` del 3 al 7) y otra vez, más bajo, medio segundo después, en otra pista. En el paso 4 el segundo paso llega cada vez antes (de 0,4 s a 0,12 s); así sigue hasta el 7.
- **Paso 7:** entra `masticar`, alto, en bucle.
- **Paso 8:** ningún paso suena, ni el suyo ni el otro. `masticar` sigue.
- **Paso 9, el charco:** sigue `masticar`.
- **Si se para o intenta retroceder:** el goteo y `pasos_mojados`, como en la 1.3.
- **Corte a negro:** `masticar` sigue dos segundos y medio y se convierte en `masticar_el`, que será el primer sonido de la 1.6.


## 1.7: sonidos nuevos (`generar_sonidos_1_7.py`)

| Archivo | Dura | Bucle | Qué es |
|---|---|---|---|
| `restaurante.wav` | 6,0 s | Sí | El murmullo de otras mesas, loza y cubiertos, lejos |
| `aplauso.wav` | 4,0 s | Sí | Una mesa pequeña que aplaude: tres o cuatro personas, cada una a su ritmo |

Nombres que espero al importarlos (tipo «Ambient Sound»): `aRestaurante`, `aAplauso`. Sigue faltando `aMaletin` (`maletin.wav`, de la 1.4).
Mientras no estén importados, esos momentos quedan en silencio: el juego los busca por nombre y no falla.

## 1.7: qué suena en cada momento

- **Toda la cena:** `restaurante`, bajo.
- **Las risas tras C1:** `risas_lejanas`. Se cortan cuando el director pregunta.
- **Defenderla:** silencio; luego `aplauso` en bucle, que sigue cuando las manos ya están quietas, hasta el corte.
- **Mentir:** se calla el restaurante. Nada más.
- **No elegir (primera vez):** se calla todo. Ríen sin sonido.
- **Contar el sueño:** `risas_lejanas`, alto; entra `masticar` por debajo, sube, y las risas se van.
- **Irse:** `pasos_nieve` y `respiracion`. En negro, `puerta`. Tras la puerta, otra vez `restaurante`.
- **«Probemos otra vez»:** silencio, con la risa congelada.
- **Lo que ocurre:** `restaurante` sube.
- **La puerta cerrada:** `reloj_tic` muy bajo, `pasos_el`, `puerta`, y silencio total hasta la mañana (`nevera_zumbido`, `reloj_tic`).
