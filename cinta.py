import pyxel
import random
from constantes import *

class Cinta:
    """Representa una cinta transportadora de paquetes.
       Gestiona el movimiento de paquetes y la interacción con trabajadores."""
    def __init__(self, x, y, tramos, sentido, piso, trabajador, camion, marcador, color_cinta=7, es_ultima=False,
                 es_generadora=False):
        # Coordenadas fijas de la cinta
        self.__x = x
        self.__y = y
        self.__tramos = tramos
        # Lista de paquetes en la cinta (None si vacío)
        self.__paquetes = [None] * tramos
        self.__piso = piso
        self.__sentido = sentido
        self.__trabajador = trabajador
        self.__camion = camion
        self.__marcador = marcador
        self.__color_cinta = color_cinta
        # Flags especiales de la cinta
        self.__es_generadora = es_generadora
        self.__es_ultima = es_ultima
        self.__siguiente_cinta = None
        self.__velocidad_frames = FRAMES_1X
        # Modo loco para nivel CRAZY
        self.__modo_loco = False

    @property
    def velocidad_frames(self):
        """Devuelve la velocidad actual de la cinta (en frames)"""
        return self.__velocidad_frames

    @velocidad_frames.setter
    def velocidad_frames(self, valor):
        """Modifica la velocidad de la cinta"""
        self.__velocidad_frames = valor

    @property
    def modo_loco(self):
        """Indica si la cinta está en modo CRAZY"""
        return self.__modo_loco

    @modo_loco.setter
    def modo_loco(self, valor):
        """Activa o desactiva el modo CRAZY"""
        self.__modo_loco = valor

    def get_piso(self):
        """Devuelve el piso al que pertenece esta cinta"""
        return self.__piso

    def set_siguiente_cinta(self, cinta):
        """Establece la siguiente cinta."""
        self.__siguiente_cinta = cinta

    def agregar_paquete(self, paquete):
        """Añade un paquete al inicio de la cinta."""
        self.__paquetes[0] = paquete

    def cambiar_velocidad_loca(self):
        """Cambia aleatoriamente la velocidad (modo CRAZY)"""
        velocidades = [FRAMES_1X, FRAMES_1_5X, FRAMES_2X]
        self.__velocidad_frames = random.choice(velocidades)

    def limpiar_paquetes(self):
        """Elimina todos los paquetes de la cinta"""
        self.__paquetes = [None] * self.__tramos

    def avanzar_paquetes(self):
        """
        Mueve todos los paquetes un tramo hacia adelante.
        Gestiona la recepción/caída de paquetes al final de la cinta.
        Devuelve True si el camión sale a repartir, False en caso contrario
        """
        ultimo_idx = self.__tramos - 1
        cambio_realizado = False
        hubo_reparto = False

        # Verificar si hay paquete al final de la cinta
        if self.__paquetes[ultimo_idx] is not None:
            if self.__trabajador.piso == self.__piso:
                # Trabajador en posición correcta: recoge el paquete
                debe_rotar = self.__es_generadora or self.__es_ultima
                es_animacion_caja = not self.__es_generadora
                tiempo_animacion = 30 if es_animacion_caja else 10
                self.__trabajador.interactuar(self.__sentido, debe_rotar, es_animacion_caja, tiempo_animacion)

                if self.__es_ultima:
                    # Última cinta: entregar al camión
                    if self.__camion.incluir_paquete():
                        hubo_reparto = True
                    self.__marcador.decrementar_paquetes_en_juego()
                    cambio_realizado = True
                else:
                    # Pasar a la siguiente cinta
                    if self.__siguiente_cinta is not None:
                        paquete_a_pasar = self.__paquetes[ultimo_idx]
                        paquete_a_pasar.cambiar_forma()
                        self.__siguiente_cinta.agregar_paquete(paquete_a_pasar)
                        self.__marcador.incrementar_puntos()
                        cambio_realizado = True

                self.__paquetes[ultimo_idx] = None
            else:
                # Trabajador no está en posición: paquete se cae
                print(f"PERDISTE: {self.__trabajador.nombre} dejó caer el paquete")
                self.__marcador.decrementar_paquetes_en_juego()
                self.__marcador.apuntar_fallo(self.__trabajador.nombre)
                self.__paquetes[ultimo_idx] = None
                cambio_realizado = True

        # Cambiar velocidad si está en modo loco
        if self.__modo_loco and cambio_realizado:
            self.cambiar_velocidad_loca()

        # Mover todos los paquetes un tramo hacia adelante
        for idx in range(ultimo_idx, 0, -1):
            if self.__paquetes[idx - 1] is not None:
                self.__paquetes[idx] = self.__paquetes[idx - 1]
                self.__paquetes[idx - 1] = None

        return hubo_reparto

    def dibujar(self):
        """Dibuja todos los paquetes de la cinta"""
        lista_dibujo = self.__paquetes.copy()
        # Invertir orden si la cinta va de derecha a izquierda
        if self.__sentido == DERECHA_A_IZQUIERDA:
            lista_dibujo.reverse()
        for t in range(len(lista_dibujo)):
            paquete = lista_dibujo[t]
            if paquete is not None:
                pos_x = self.__x + ANCHURA_TRAMO_CINTA * t + 1
                pos_y = self.__y - paquete.h + 2
                pyxel.blt(pos_x, pos_y, 0, paquete.u, paquete.v, paquete.w, paquete.h, 0)