# Dificultad
NUM_VIDAS = 3

# ESTADO DEL JUEGO
ESTADO_GAME_OVER = 0
ESTADO_EN_JUEGO = 1
ESTADO_JEFE = 2
ESTADO_MENU = 3

# NIVEL DIFICULTAD
FACIL = 0
MEDIO = 1
EXTREMO = 2
CRAZY = 3

# FRAMES
FRAMES_1X = 12
FRAMES_1_5X = 9
FRAMES_2X = 6
DIVISOR_COMUN = 3

# Dirección de la cinta
IZQUIERDA_A_DERECHA = 1
DERECHA_A_IZQUIERDA = -1

# Configuracion de alturas de pisos
DATOS_SUELTA = {"x": 470, "y": 231, "largo": 10}
# x_roja: cintas rojas (donde está Mario, van de IZQUIERDA_A_DERECHA)
# x_verde: cintas verdes (donde está Luigi, van de DERECHA_A_IZQUIERDA)
# y_extra_roja y y_extra_verde son ajustes en Y (verticales) para posicionar las cintas.
    # Son "extras" que se suman a una altura base calculada
    # Sirven para ajustar finamente dónde aparece cada cinta en su piso
CONFIG_FACIL = {
    0: {"x_roja": 170, "y_extra_roja": 13, "x_verde": 170, "y_extra_verde": 15, "largo": 26},
    1: {"x_roja": 170, "y_extra_roja": 4, "x_verde": 170, "y_extra_verde": 4, "largo": 26},
    2: {"x_roja": 170, "y_extra_roja": 0, "x_verde": 163, "y_extra_verde": 18, "largo": 27},
}

CONFIG_MEDIO = {
    0: {"x_roja": 170, "y_extra_roja": -56, "x_verde": 170, "y_extra_verde": -55, "largo": 26},
    1: {"x_roja": 170, "y_extra_roja": -42, "x_verde": 170, "y_extra_verde": -32, "largo": 26},
    2: {"x_roja": 170, "y_extra_roja": -28, "x_verde": 170, "y_extra_verde": -20, "largo": 26},
    3: {"x_roja": 168, "y_extra_roja": 6, "x_verde": 163, "y_extra_verde": -15, "largo": 28},
    4: {"x_roja": 170, "y_extra_roja": 20, "x_verde": 163, "y_extra_verde": 20, "largo": 6},
}

CONFIG_EXTREMO = {
    0: {"x_roja": 170, "y_extra_roja": -17, "x_verde": 170, "y_extra_verde": -15, "largo": 26},
    1: {"x_roja": 170, "y_extra_roja": -24, "x_verde": 170, "y_extra_verde": -15, "largo": 26},
    2: {"x_roja": 170, "y_extra_roja": -18, "x_verde": 170, "y_extra_verde": -23, "largo": 26},
    3: {"x_roja": 168, "y_extra_roja": -3, "x_verde": 163, "y_extra_verde": -7, "largo": 26},
    4: {"x_roja": 170, "y_extra_roja": 10, "x_verde": 163, "y_extra_verde": 8, "largo": 26},
    5: {"x_roja": 170, "y_extra_roja": 10, "x_verde": 163, "y_extra_verde": 10, "largo": 30},
}


# Configuracion escenario
PUNTOS_POR_REPARTO = 10
ALTURA_PAQUETE = 8
ANCHO_PAQUETE = 4
MAX_CINTAS = 10
POSICION_PISO_MAS_ALTO = 10
MARGEN_PISOS = 5
TRAMOS_POR_CINTA = 18
GAP_ENTRE_CINTAS = 18
ANCHURA_TRAMO_CINTA = 10
ALTURA_CINTA = 5
ALTURA_PISO = ALTURA_CINTA * 2 + GAP_ENTRE_CINTAS * 3 + MARGEN_PISOS
ANCHURA_PAQUETE = 10
ALTURA_PAQUETE = 5
GAP_ENTRE_PAQUETES = 2
POSICION_CINTA = 250
NUM_PAQUETES_CAMION = 3
ESTADO_DESCANSO = 4