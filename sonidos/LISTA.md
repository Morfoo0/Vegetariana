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
