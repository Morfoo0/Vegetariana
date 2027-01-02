// Salas
#define SALA_TITULO 2
#define SALA_COMIDA 3
#define SALA_ALTERNO 4
// 1.2 La nevera
#define SALA_NEVERA 5
#define SALA_DESAYUNO 6
#define SALA_DORMITORIO 7
#define SALA_PASILLO 8
// 1.3 Pesadilla: el granero
#define SALA_GRANERO 9
// 1.1 Una esposa sin nada especial: la cocina, de noche. Aqui empieza la partida.
#define SALA_ESPOSA 10
// 1.4 La manana de la carne: la cocina, de dia. Las dos veces en la misma sala.
#define SALA_CARNE 11
// 1.5 Pesadilla: la cara
#define SALA_CARA 12
// 1.6 Los meses: la misma cocina en tres visitas
#define SALA_MESES 13
// 1.7 La cena con el director, y esa noche: la puerta cerrada
#define SALA_CENA 14
#define SALA_PUERTA 15

// En todas las habitaciones el hotspot 1 es la puerta: se cruza con un clic, sin verbo.
#define HOTSPOT_PUERTA 1

// Los clics sobre cElla llegan a on_call() de la habitacion como CLIC_ELLA + modo del cursor.
#define CLIC_ELLA 100

import void Menu_Abrir();
