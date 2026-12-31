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
  // 1.3 El granero
  SON_GOTEO_DENTRO,
  SON_GOTEO_CERCA,
  SON_GOTEO_MAS_CERCA,
  SON_GOTEO_ENCIMA,
  SON_PASOS_MOJADOS,
  SON_MASTICAR,
  SON_RISAS,
  SON_SOLO_MASTICAR,
  SON_SIGUE_MASTICANDO,
  SON_BOLSA,
  // Paso sin sonido propio.
  SON_NADA
};

import String Linea(Character *quien, int numero);
import String Opcion(TextoOpcion cual);
import String Acotacion(TextoSonido cual);
