// Sonido. Los bucles van cada uno en su pista; los sonidos sueltos, aparte.
// Al salir de una sala se calla todo: cada sala pone lo suyo en room_Load.
// Con el menu abierto, todo queda en pausa.

// Volumenes de LISTA.md.
#define VOL_MUY_BAJO 14
#define VOL_BAJO 30
#define VOL_MEDIO 45
#define VOL_NORMAL 60
#define VOL_ALTO 95

enum PistaSonido {
  ePistaAmbiente = 0,  // la nevera, el vaho del granero
  ePistaReloj,
  ePistaVoz,           // lo que sale de un cuerpo: tarareo, respiracion, masticar
  ePistaLejos,         // las risas
  ePistaPasos,
  ePistaPasos2
};

// Pone un bucle en su pista. Si ya sonaba ese mismo, solo cambia el volumen (0 a 100).
import void Son_Bucle(PistaSonido pista, AudioClip *clip, int volumen);
import void Son_Volumen(PistaSonido pista, int volumen);
import void Son_Parar(PistaSonido pista);
// Un sonido suelto, una vez.
import void Son_Una(AudioClip *clip, int volumen);
// Lo mismo, buscando el clip por su nombre ("aTelefono"): para los que pueden no estar importados todavia.
// Si el clip no existe no suena nada y devuelven false.
import bool Son_BucleNombre(PistaSonido pista, String nombre, int volumen);
import bool Son_UnaNombre(String nombre, int volumen);
// Un solo paso: suena en la pista de pasos y se corta a los 'fotogramas'.
import void Son_Paso(AudioClip *clip, int volumen, int fotogramas);
// El mismo paso, otra vez, en la segunda pista de pasos: alguien pisa detras (1.5).
import void Son_PasoEco(AudioClip *clip, int volumen, int fotogramas);
import void Son_PararSueltos();
import void Son_PararTodo();
// Baja todo hasta callarlo en esos fotogramas. No bloquea: sirve durante un fundido.
import void Son_Fundir(int fotogramas);
import void Son_Pausa(bool si);
// Camina (bloquea) con sus pasos sonando.
import void Andar_Sonando(Character *quien, int x, int y, AudioClip *pasos, int volumen);
