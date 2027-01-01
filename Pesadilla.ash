// Pesadilla: el camino. Sin interfaz, sin retrato, sin inventario: solo se avanza.
// El camino se monta con piezas que se repiten de una pesadilla a otra (1.3, 1.5 y 1.12):
// arbol partido, puerta, cinco piezas colgadas y charco, siempre en ese orden.
// Cada sala monta sus pasos con Pesadilla_Anadir y despues llama a Pesadilla_Empezar.
//
// Avanzar: clic izquierdo, flecha arriba, W, espacio o Intro.
// Si el jugador se para, el goteo se acerca y lo negro entra por los bordes. Si intenta
// retroceder (clic derecho, flecha abajo, S o Retroceso), se oyen pasos mojados, pero el camino no se mueve.

enum PiezaCamino {
  eCaminoBosque,    // el bosque de noche, los pies en la nieve
  eCaminoArbol,     // arbol partido. Variante: hojas que le quedan al lado vivo (2, 1 o 0)
  eCaminoTroncos,   // los troncos se cierran detras
  eCaminoPuerta,    // la puerta del granero. Variante: 0 la del granero, 1 la de la cocina
  eCaminoDentro,    // dentro: vaho y goteo
  eCaminoPieza,     // pieza colgada que hay que apartar. Variante: cual de las cinco (1 a 5)
  eCaminoClaro,     // el claro con sol, las familias de espaldas
  eCaminoManos,     // las manos y el camison, empapados
  eCaminoCharco,    // el charco y la cara que las ondas no dejan ver. Variante: 0 la cara, 1 mas cerca, 2 ya no esta,
                    // 3 mas cerca y en el suelo de la cocina (1.5)
  eCaminoCocina,    // 1.5: la cocina de casa, sin color y con el reloj sin agujas. Variante: 0 vacia, 1 hay alguien demasiado cerca
  eCaminoVentana    // 1.5: la ventana de la cocina. Variante: 0 con su cortina, 1 las cinco piezas cuelgan donde estaba,
                    // 2 giran despacio, a la vez, hacia ella, 3 ya la miran, 4 se quedan quietas de golpe y en el cristal,
                    // entre ellas, se refleja alguien con el pelo largo, sin rasgos, que mastica.
                    // Con la cortina (0), cada avance la hace temblar mas y marca detras una silueta que corre.
};

// Lo que empieza a sonar al llegar a un paso (LISTA.md). El vaho, los pasos, el roce y el goteo
// los pone el camino solo.
enum SonidoPaso {
  ePasoNada,
  ePasoGota,          // una gota suelta, dentro
  ePasoMasticar,      // alguien mastica, bajo
  ePasoRisas,         // risas lejanas; se sigue masticando
  ePasoSoloMasticar   // las risas se cortan en seco; se mastica mas alto
};

// Cuando se da el ultimo paso, la sala recibe este valor en on_call().
#define PESADILLA_FIN 900

import void Pesadilla_Limpiar();
// 'esfuerzo' es cuantas veces hay que avanzar para pasar la pieza y 'linea', el numero del guion
// (0 si el paso no tiene linea).
import void Pesadilla_Anadir(PiezaCamino pieza, int variante, int esfuerzo, int linea, SonidoPaso sonido);
// Pasos dobles (1.5), para el ultimo paso anadido: cada paso del jugador suena otra vez 'fotogramas' despues.
// 'al_final' es el retraso en el ultimo avance del paso: si es menor, los pasos dobles se aceleran.
import void Pesadilla_Eco(int fotogramas, int al_final);
// En el ultimo paso anadido no se oye ningun paso: se han parado.
import void Pesadilla_SinPasos();
// 'quien' es de quien son los ojos y las lineas: cElla en 1.3 y 1.5, cMarido en 1.12.
import void Pesadilla_Empezar(Character *quien);
// Para el corte final: lo deja todo en negro y sin lineas. No toca lo que suena.
import void Pesadilla_Negro();
// Devuelve el raton y deja de escuchar al jugador. Llamar antes de salir de la sala.
import void Pesadilla_Terminar();