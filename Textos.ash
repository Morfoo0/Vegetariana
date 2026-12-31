// Todos los textos estan en Textos.asc. Las escenas solo usan numeros.

enum TextoOpcion {
  OP_LLEVARLA,
  OP_SACUDIRLA,
  OP_NOMBRE,
  OP_VOLVER,
  OP_QUE_TE_PASA,
  // 1.1: lo que le pregunta al Hablar con ella
  OP_CAMISA,
  OP_MANANA,
  OP_DUELE,
  OP_GRIS_1,
  OP_GRIS_2,
  OP_GRIS_3,
  OP_GRIS_4
};

import String Linea(Character *quien, int numero);
import String Opcion(TextoOpcion cual);
