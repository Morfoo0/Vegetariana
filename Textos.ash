// Todos los textos estan en Textos.asc. Las escenas solo usan numeros.

enum TextoOpcion {
  OP_LLEVARLA,
  OP_SACUDIRLA,
  OP_NOMBRE,
  OP_VOLVER,
  OP_QUE_TE_PASA,
  OP_GRIS_1,
  OP_GRIS_2,
  OP_GRIS_3,
  OP_GRIS_4
};

enum TextoSonido {
  SON_ZUMBIDO,
  SON_TARAREO,
  SON_RESPIRA,
  SON_RESPIRA_DETRAS,
  SON_GOTEO,
  SON_FIN
};

import String Linea(Character *quien, int numero);
import String Opcion(TextoOpcion cual);
import String Acotacion(TextoSonido cual);
