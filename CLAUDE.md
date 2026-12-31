# Vegetariana

Aventura gráfica en AGS 3.6.3, proyecto personal de un fan basado en la novela de Han Kang.
Plan completo (escenas, guion de 1.7, finales): Doc «Vegetariana: plan maestro del juego», https://claude.ai/artifact/UXdpQ3HUqFiMk8SAgG5K8E. Léelo antes de trabajar en una escena. El guion con las líneas numeradas está en su pestaña «Guion cap. 1». Lo único vigente es el Doc: no hay copia en esta carpeta.

## Regla principal: el juego nunca vuelve atrás

- Cada «regreso» es una escena nueva, idéntica a la anterior: A (la comida), B (camino alterno), C (la comida otra vez), D, E... Solo el esposo recuerda las anteriores; los demás la viven por primera vez.
- Técnicamente es la misma habitación con un número de repetición mayor, que decide qué cambia. No se duplica el arte ni se cargan partidas para repetir.
- Los recuerdos son variables globales que solo se acumulan, nunca se borran ni bajan. Se marcan al terminar cada camino alterno.

## Reglas de trabajo

- No hagas commits, push ni cambios de rama. De git se encarga Chris.
- Con el editor abierto, trabaja por el MCP `ags` y guarda con `save_project`.
- Cuando una escena esté lista, avisa y resume qué archivos cambiaste.
- No pases a la escena siguiente sin permiso de Chris.

## Reglas de la historia

1. La historia es la de la novela. Hay otros caminos, pero todos llevan de nuevo a ella. Los tres finales empiezan después de la última imagen del libro.
2. El marido recuerda todas las escenas anteriores: sabe lo que viene, y aun así tiene que vivirlo.
3. Solo somos Yeong-hye en las pesadillas. Su cara no se ve nunca.
4. La voz razonable es el antagonista: educada, sensata, siempre a favor de lo normal. Su «Probemos otra vez» no es otra oportunidad: lo obliga a vivirlo de nuevo.
5. Lo irreversible ocurre una sola vez, fuera de cuadro y sin vuelta atrás. La violencia, la autolesión y el sexo se cuentan con cortes, sonido y consecuencias.
6. El ayuno perturba. Se ve desde fuera, sin cifras ni métodos, y nunca es bello ni liberador.
7. Los diálogos son nuestros, no del libro. Publicar o vender el juego requeriría permiso.
8. El capítulo 2 es abuso contado por quien lo comete: él lo llama arte; el juego no debe darle la razón.

Los capítulos 2 y 3 son una propuesta por conversar, no están cerrados.

## Base técnica

- AGS 3.6.3, 320 × 240: 180 píxeles de escena y 60 de interfaz.
- Texto en Unicode y una fuente con tildes, ñ, ¿, ¡ y comillas « ».
- Cuatro estados: relato, decisión, pesadilla y escena sin control.
  - Relato: cinco verbos (Mirar, Hablar, Tomar, Usar, Tragar), inventario, retrato y barómetro. Tragar va en rojo y separado. Se camina con clic en el suelo o en una puerta.
  - Decisión: dos opciones y una barra que se vacía. Si el tiempo se agota, el marido se calla, y eso también cuenta. Sin límite de tiempo, Tragar aparece como tercera opción y hace exactamente lo mismo.
  - Pesadilla: nada en pantalla; solo se avanza.
- Variables globales: `barometro`, `baro_cap1`, `baro_cap2`, `baro_cap3`, `vueltas_vividas`, `pregunto_sueno` y una `rec_...` por cada camino alterno que ya recuerda (la tabla está en el guion de cada escena).
- `pregunto_sueno` se activa en 1.4, al Hablar con ella y elegir «¿Qué soñaste?».
- Cada decisión define sus repeticiones, segundos, opciones, caminos alternos y lo que cambia en la habitación.
- Autoguardado al empezar cada escena. Al cargar, se arranca desde el inicio de esa escena.
- Una sola partida, sin guardado manual. Se puede empezar desde un capítulo ya terminado.
- Opción de accesibilidad para alargar o quitar el tiempo límite.
- Barómetro: cada capítulo empieza en 0 y va de -6 (Juzgas) a +6 (Ves). Se dibuja horizontal, con 13 casillas, a la derecha del panel. El retrato tiene cuatro estados: juzga, duda, mira y ve.
- Suma final = capítulo 1 + capítulo 2 + (2 × capítulo 3). +8 o más: In-hye por fin ve. De -7 a +7: In-hye hereda el sueño. -8 o menos: gana la voz razonable. Los umbrales se ajustan jugando.
- Líneas de voz numeradas por personaje desde el guion, para unirlas después con su audio. Las voces se graban al final.
- La narración del marido sale en el panel de abajo, en lugar de los verbos. En la escena solo van frases cortas de otros personajes y las que se dicen durante una decisión.
- Los verbos se ven apagados siempre que no se puedan usar.
- Todos los textos están en `Textos.asc`, con el número del guion. Las escenas solo usan números.
- Durante la barra de tiempo, solo frases cortas en segundo plano, nunca `Say` ni nada que bloquee.

## Orden de construcción

Primero las mecánicas con rectángulos grises; el arte llega cuando la cena (1.7) ya funcione.

1. Relato en una habitación gris.
2. Decisión: opciones, barra, caminos alternos, número de repetición y recuerdos que se acumulan.
3. Pesadilla: avanzar y nada más.
4. Prueba: la cena entera sin arte. Si no angustia en gris, se corrige aquí.
5. Arte y sonido de la cena, con el aspecto del demo web: fija paleta, luz y tamaño de las figuras.
6. Resto del capítulo 1, escena por escena, con el visto bueno de Chris en cada una.
