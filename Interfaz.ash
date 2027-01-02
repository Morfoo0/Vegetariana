// Los 60 pixeles de abajo: verbos, retrato, barometro, inventario, narracion y estados del juego.

enum EstadoJuego {
  eTitulo = 0,
  eRelato,
  eDecision,
  ePesadilla,
  eSinControl
};

import void Estado_Poner(EstadoJuego nuevo);
import EstadoJuego Estado_Actual();
import void Verbo_Elegir(CursorMode modo);
// Deja encendido solo Tragar. Hay que quitarlo al salir de la escena.
import void Verbos_SoloTragar(bool si);
// Apaga todos los verbos aunque se pueda andar: solo queda ir hacia la puerta. Hay que quitarlo al salir de la escena.
import void Verbos_Ninguno(bool si);
// Apaga los verbos uno a uno; Tragar es el ultimo. Bloquea mientras dura.
import void Verbos_Apagar();
import void Barometro_Sumar(int n);

// El marido narra en el panel de abajo, en lugar de los verbos. Bloquea; un clic lo adelanta.
import void Narrar(int numero);
// Los demas hablan en la escena.
import void Ella_Dice(int numero);
import void Ella_Dice_En(int x, int y, int ancho, int numero);
import void Voz_Dice(int numero);
// Cualquier otro (el jefe, por telefono), en un sitio de la escena.
import void Dice_En(Character *quien, int x, int y, int ancho, int numero);
// Deja el panel sin verbos, sin retrato y sin inventario (la puerta cerrada). El barometro se queda. Hay que quitarlo al salir.
import void Panel_Desnudo(bool si);
// Frase corta que no bloquea: la unica permitida durante la barra de tiempo.
import void Frase_Fondo(Character *quien, int numero);

// Tapa la escena, no el panel. Cada habitacion lo quita en room_Load.
import void Negro(bool si);
import void Corte_A(int sala);
// Corte, la voz dice su linea y empieza la repeticion siguiente. Antes hay que marcar el recuerdo.
import void Camino_Terminar(int sala, int linea_voz);
