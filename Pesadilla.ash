// Pesadilla: el camino. Sin interfaz, sin retrato, sin inventario: solo se avanza.
// El camino se monta con piezas que se repiten de una pesadilla a otra (1.3, 1.5 y 1.12):
// arbol partido, puerta, cinco piezas colgadas y charco, siempre en ese orden.
// Cada sala monta sus pasos con Pesadilla_Anadir y despues llama a Pesadilla_Empezar.
//
// Avanzar: clic izquierdo, flecha arriba, W, espacio o Intro.
// Si el jugador se para, el goteo se acerca. Si intenta retroceder (clic derecho,
// flecha abajo, S o Retroceso), se oyen pasos mojados, pero el camino no se mueve.

enum PiezaCamino {
  eCaminoBosque,    // el bosque de noche, los pies en la nieve
  eCaminoArbol,     // arbol partido. Variante: hojas que le quedan al lado vivo (2, 1 o 0)
  eCaminoTroncos,   // los troncos se cierran detras
  eCaminoPuerta,    // la puerta del granero. Variante: 0 luz roja por debajo, 1 con el tirador de la cocina
  eCaminoDentro,    // dentro: vaho y goteo
  eCaminoPieza,     // pieza colgada que hay que apartar. Variante: cual de las cinco (1 a 5)
  eCaminoClaro,     // el claro con sol, las familias de espaldas
  eCaminoManos,     // las manos y el camison, empapados
  eCaminoCharco     // el charco y la cara que las ondas no dejan ver
};

// Cuando se da el ultimo paso, la sala recibe este valor en on_call().
#define PESADILLA_FIN 900

import void Pesadilla_Limpiar();
// 'esfuerzo' es cuantas veces hay que avanzar para pasar la pieza. 'linea' es el numero del guion
// (0 si el paso no tiene linea) y 'sonido', la acotacion escrita mientras no haya audio (SON_NADA si no hay).
import void Pesadilla_Anadir(PiezaCamino pieza, int variante, int esfuerzo, int linea, TextoSonido sonido);
// 'quien' es de quien son los ojos y las lineas: cElla en 1.3 y 1.5, cMarido en 1.12.
import void Pesadilla_Empezar(Character *quien);
// Para el corte final: lo deja todo en negro y sin lineas.
import void Pesadilla_Negro();
// Acotacion de sonido escrita, arriba. No bloquea.
import void Pesadilla_Acotar(TextoSonido sonido, int fotogramas);
// Devuelve el raton y deja de escuchar al jugador. Llamar antes de salir de la sala.
import void Pesadilla_Terminar();
