import pyxel
from constantes import *

# Configuración de offsets visuales para animaciones de coger/dejar paquetes
AJUSTES_VISUALES = {
    "Mario": {
        0: {"coger": (0, 0), "dejar": (0, 0)},
        1: {"coger": (0, 0), "dejar": (0, 0)},
        2: {"coger": (0, 0), "dejar": (0, 0)},
        3: {"coger": (0, 0), "dejar": (0, 0)},
        4: {"coger": (0, 0), "dejar": (0, 0)},
    },
    "Luigi": {
        0: {"coger": (0, 0), "dejar": (0, 0)},
        1: {"coger": (0, 0), "dejar": (0, 0)},
        2: {"coger": (0, 0), "dejar": (0, 0)},
        3: {"coger": (0, 0), "dejar": (0, 0)},
        4: {"coger": (0, 0), "dejar": (0, 0)},
    }
}


class Trabajador:
    """Representa a Mario o Luigi.
       Gestiona el movimiento entre pisos y las animaciones de interacción con paquetes."""

    def __init__(self, x, y, max_pisos, nombre):
        # Posición del trabajador
        self.__x = x
        self.__y = y
        self.__piso = max_pisos - 1
        self.__max_pisos = max_pisos
        self.__nombre = nombre

        # Para que el trabajador sepa hacia donde mirar en base al sentido de la cinta
        if nombre == "Mario":
            self.__direccion = -1  # Mario mira a la izquierda
        else:
            self.__direccion = 1  # Luigi mira a la derecha

        # Diccionario con las alturas Y de cada piso
        self.__coordenadas_pisos = {}
        # Variables para animaciones
        self.__timer_accion = 0
        self.__sentido_animacion = 0
        self.__hacer_giro = False
        self.__duracion_actual = 10
        self.__cansado = False
        self.__usar_anim_caja = False
        self.__ajuste_suelo = 4

    @property
    def x(self):
        """Coordenada X del trabajador"""
        return self.__x

    @x.setter
    def x(self, valor):
        """Modifica la coordenada X"""
        self.__x = valor

    @property
    def y(self):
        """Coordenada Y del trabajador"""
        return self.__y

    @y.setter
    def y(self, valor):
        """Modifica la coordenada Y"""
        self.__y = valor

    @property
    def piso(self):
        """Devuelve el piso actual del trabajador"""
        return self.__piso

    @property
    def nombre(self):
        """Devuelve el nombre del trabajador (Mario o Luigi)"""
        return self.__nombre

    @property
    def direccion(self):
        """Devuelve la dirección hacia la que mira el trabajador"""
        return self.__direccion

    @property
    def max_pisos(self):
        """Devuelve el número máximo de pisos"""
        return self.__max_pisos

    @property
    def cansado(self):
        """Indica si el trabajador está en estado de descanso"""
        return self.__cansado

    def configurar_alturas(self, diccionario_alturas):
        """Asigna las coordenadas Y de cada piso.
           diccionario_alturas: Diccionario {piso: altura_y}"""
        self.__coordenadas_pisos = diccionario_alturas
        if self.__piso in self.__coordenadas_pisos:
            self.__y = self.__coordenadas_pisos[self.__piso]

    def mirar_izquierda(self):
        """Cambia la dirección del sprite a la izquierda"""
        self.__direccion = -1

    def mirar_derecha(self):
        """Cambia la dirección del sprite a la derecha"""
        self.__direccion = 1

    def set_cansado(self, estado):
        """Establece el estado de descanso del trabajador"""
        self.__cansado = estado

    def interactuar(self, sentido_cinta, debe_rotar, usar_caja=False, duracion=10):
        """Inicia una animación de interacción con una cinta.
        sentido_cinta: Dirección de la cinta (1 o -1)
        debe_rotar: Si debe girar durante la animación
        usar_caja: Si usa animación de coger/dejar caja
        duracion: Duración en frames de la animación
        """
        if not self.__cansado:
            self.__duracion_actual = duracion
            self.__timer_accion = self.__duracion_actual
            self.__sentido_animacion = sentido_cinta
            self.__hacer_giro = debe_rotar
            self.__usar_anim_caja = usar_caja

    def mover_piso_arriba(self):
        """Sube al trabajador un piso si es posible"""
        if self.__piso > 0 and not self.__cansado:
            self.__piso -= 1
            if self.__piso in self.__coordenadas_pisos:
                self.__y = self.__coordenadas_pisos[self.__piso]
            else:
                self.__y -= 48

    def mover_piso_abajo(self):
        """Baja al trabajador un piso si es posible"""
        if self.__piso < self.__max_pisos - 1 and not self.__cansado:
            self.__piso += 1
            if self.__piso in self.__coordenadas_pisos:
                self.__y = self.__coordenadas_pisos[self.__piso]
            else:
                self.__y += 48

    def dibujar_trabajador1(self):
        """Dibuja a Mario (trabajador 1)"""
        if self.__cansado:
            self.__dibujar_animacion_cansado(es_mario=True)
        else:
            self.__dibujar_sprite_generico(0)

    def dibujar_trabajador2(self):
        """Dibuja a Luigi (trabajador 2)"""
        if self.__cansado:
            self.__dibujar_animacion_cansado(es_mario=False)
        else:
            self.__dibujar_sprite_generico(16)

    def __dibujar_animacion_cansado(self, es_mario):
        """Dibuja la animación de descanso del trabajador."""
        frame_actual = (pyxel.frame_count // 15) % 2
        x_dibujo = 500 if es_mario else 45
        y_dibujo = 180 if es_mario else 240
        u_dibujar = 0 if es_mario else 16
        v_dibujar = 96 if frame_actual == 0 else 112
        pyxel.blt(x_dibujo, y_dibujo, 0, u_dibujar, v_dibujar, 16, 16, 0)

    def __dibujar_sprite_generico(self, u_base):
        """Dibuja el sprite del trabajador con animaciones de acción.
           u_base: Coordenada U base del sprite (0 para Mario, 16 para Luigi)"""
        mitad_tiempo = self.__duracion_actual // 2
        y_visual = self.__y + self.__ajuste_suelo
        x_visual = self.__x

        if self.__timer_accion > 0:
            # Calcular dirección de animación
            if self.__hacer_giro:
                d = -1 * self.__sentido_animacion if self.__timer_accion > mitad_tiempo else self.__sentido_animacion
            else:
                d = self.__sentido_animacion

            if self.__usar_anim_caja:
                # Animación de coger/dejar caja
                config_personaje = AJUSTES_VISUALES.get(self.__nombre, {})
                ajustes_piso = config_personaje.get(self.__piso, {"coger": (0, 0), "dejar": (0, 0)})
                u_final = u_base + 96

                if self.__timer_accion > mitad_tiempo:
                    # Primera mitad: coger
                    v_sprite = 16
                    off_x, off_y = ajustes_piso["coger"]
                else:
                    # Segunda mitad: dejar
                    v_sprite = 0
                    off_x, off_y = ajustes_piso["dejar"]

                x_visual += off_x
                y_visual += off_y
            else:
                # Animación de palanca normal
                u_final = u_base
                v_sprite = 16 if self.__timer_accion > mitad_tiempo else 32

            self.__timer_accion -= 1
            pyxel.blt(x_visual, y_visual, 0, u_final, v_sprite, 16 * d, 16, 0)
        else:
            # Sprite en reposo
            pyxel.blt(self.__x, y_visual, 0, u_base, 0, 16 * self.__direccion, 16, 0)