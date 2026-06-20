import pyxel
from constantes import *


class Camion:
    """Representa el camión que recibe paquetes y hace repartos.
       Gestiona su capacidad, estado del motor y animación."""

    def __init__(self, x, y, marcador, capacidad=NUM_PAQUETES_CAMION):
        # Coordenadas fijas del camión
        self.__x = x
        self.__y = y
        self.__num_paquetes = 0
        self.__marcador = marcador
        self.__capacidad = capacidad
        self.__arrancado = False

        # Configuración de sprites
        self.__u_parado = 0
        self.__v_parado = 192
        self.__w_parado = 75
        self.__h_parado = 60
        self.__u_arrancado = 0
        self.__v_arrancado = 192
        self.__w_arrancado = 75
        self.__h_arrancado = 60

    @property
    def num_paquetes(self):
        """Devuelve el número actual de paquetes en el camión"""
        return self.__num_paquetes

    @property
    def arrancado(self):
        """Indica si el motor del camión está arrancado"""
        return self.__arrancado

    def incluir_paquete(self):
        """Añade un paquete al camión.
           Si se completa la capacidad, sale a repartir."""
        self.__num_paquetes += 1

        # Camión lleno: sale a repartir
        if self.__num_paquetes == self.__capacidad:
            print("El camion hace un reparto")
            self.__num_paquetes = 0
            self.__arrancado = False
            self.__marcador.apuntar_entrega()
            return True

        # Falta un paquete: arranca el motor
        elif self.__num_paquetes == self.__capacidad - 1:
            print("Motor arrancado, listo para salir")
            self.__arrancado = True
            return False

        return False

    def dibujar(self):
        """Dibuja el camión y los paquetes que contiene"""
        if self.__arrancado:
            # Camión arrancado con vibración
            vibracion = 1 if pyxel.frame_count % 4 < 2 else 0
            diferencia_altura = self.__h_parado - self.__h_arrancado
            pyxel.blt(self.__x, self.__y + diferencia_altura + vibracion, 0,
                      self.__u_arrancado, self.__v_arrancado, self.__w_arrancado, self.__h_arrancado, 0)
        else:
            # Camión parado
            pyxel.blt(self.__x, self.__y, 0,
                      self.__u_parado, self.__v_parado, self.__w_parado, self.__h_parado, 0)

        # Dibujar paquetes dentro del camión
        for i in range(self.__num_paquetes):
            columna = i % 2
            fila = i // 2
            offset_x = 35 + (columna * 20)
            offset_y = 29 - (fila * 14)
            offset_vibracion = 1 if (self.__arrancado and pyxel.frame_count % 4 < 2) else 0
            ajuste_y_cajas = (self.__h_parado - self.__h_arrancado) if self.__arrancado else 0

            pyxel.blt(self.__x + offset_x, self.__y + offset_y + offset_vibracion + ajuste_y_cajas,
                      0, 0, 48, 16, 16, 0)