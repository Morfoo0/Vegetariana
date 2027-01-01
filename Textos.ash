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
  OP_GRIS_4,
  // 1.4: lo que contesta al telefono, lo que le pregunta a ella y la decision al salir
  OP_DORMIDO,
  OP_MUJER,
  OP_LOCA,
  OP_COMER,
  OP_SONASTE,
  OP_DEVOLVER,
  OP_AYUDAR,
  // 1.6: lo que le pregunta en cada visita; cada vez una menos
  OP_OTRA_VEZ,
  OP_CORBATA,
  OP_NO_DUERMES,
  OP_QUE_TE_HE_HECHO,
  OP_MEDICO,
  OP_TAMPOCO
};

// Acotaciones escritas: ocupan el sitio de un sonido que todavia no esta importado.
// Cuando el sonido se conecte, su acotacion se quita de aqui.
enum TextoAcotacion {
  AC_TELEFONO,
  AC_OFICINA,
  AC_MALETIN,
  AC_ASCENSOR,
  AC_MASTICA_EL
};

import String Linea(Character *quien, int numero);
import String Opcion(TextoOpcion cual);
import String Acotacion(TextoAcotacion cual);
