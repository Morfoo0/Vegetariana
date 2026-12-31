// Partida unica: se guarda sola al empezar cada escena y al cargar arranca desde ese inicio.
// No usa las partidas de AGS: escribe solo los recuerdos y la escena, asi que nada se rebobina.

// Llamar en room_Load de cada escena.
import void Escena_Empezar(int sala);
// Llamar al terminar un camino alterno, despues de marcar su recuerdo: empieza la repeticion siguiente.
import void Escena_Repetir(int sala);

import bool Partida_Existe();
import bool Partida_Cargar();
import void Partida_Nueva(int primeraSala);

import void Opciones_Guardar();
import void Opciones_Cargar();
