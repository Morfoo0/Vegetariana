// Dos opciones y una barra que se vacia. El resultado llega a on_call() de la habitacion.

// CALLAR: se acabo el tiempo o, sin limite, se pulso Tragar.
enum ResultadoDecision {
  DECIDE_A = 1,
  DECIDE_B = 2,
  DECIDE_CALLAR = 3
};

// Valores de modo_tiempo.
enum ModoTiempo {
  TIEMPO_NORMAL = 0,
  TIEMPO_DOBLE = 1,
  TIEMPO_SIN_LIMITE = 2
};

import void Decision_Empezar(String opcionA, String opcionB, int segundos);
// Un solo boton, sin barra ni Tragar: no hay nada que decidir.
import void Decision_Unica(String opcion);
import void Decision_Elegir(ResultadoDecision resultado);
// La quita sin resultado (al empezar una partida nueva desde el menu).
import void Decision_Cancelar();
// Recoloca los botones cuando cambia la opcion de tiempo.
import void Decision_Disponer();
