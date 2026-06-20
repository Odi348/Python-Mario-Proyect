import pyxel
from constantes import *


class Paquete:
    """
    Representa un paquete que se desplaza por las cintas transportadoras.
    Gestiona su estado visual, cambiando de sprite a medida que avanza
    por los distintos procesos de empaquetado (botellas).
    """

    def __init__(self):
        # Inicializamos el contador de botellas (lógica interna)
        self.num_botellas = 0

        # Lista de tuplas (u, v, w, h) que definen las coordenadas en el banco de imágenes
        # para cada fase visual del paquete.
        # Fase 0: Caja vacía -> Fase final: Caja cerrada y precintada.
        self.formas = [
            (16, 48, 16, 16),  # Fase 1: Caja abierta
            (16, 64, 16, 16),  # Fase 2: Con botella
            (0, 64, 16, 16),  # Fase 3: Llenándose
            (0, 80, 16, 16),  # Fase 4: Casi llena
            (16, 80, 16, 16),  # Fase 5: Cerrada
            (0, 48, 16, 16)  # Fase 6: Lista para entrega
        ]

        # Índice que controla en qué fase de empaquetado está el paquete
        self.indice_actual = 0

        # Establece las coordenadas del sprite inicial
        self.actualizar_datos_sprite()

    def actualizar_datos_sprite(self):
        """
        Actualiza las variables de dibujo (u, v, w, h) basándose en el
        índice actual del paquete dentro de la lista 'formas'.
        """
        # Si el índice es válido, cogemos la forma correspondiente
        if self.indice_actual < len(self.formas):
            self.u, self.v, self.w, self.h = self.formas[self.indice_actual]
        else:
            # Si nos pasamos del índice (seguridad), usamos la última forma disponible
            self.u, self.v, self.w, self.h = self.formas[-1]

    def cambiar_forma(self):
        """
        Avanza el paquete a la siguiente fase de empaquetado.
        Se llama cuando el paquete pasa de una cinta a la siguiente.
        """
        # Solo cambiamos si no hemos llegado ya a la última forma
        if self.indice_actual < len(self.formas) - 1:
            self.indice_actual += 1
            # Tras aumentar el índice, actualizamos las coordenadas de dibujo
            self.actualizar_datos_sprite()