import pyxel
from constantes import *


class Marcador:
    """Gestiona la puntuación, vidas y estadísticas del juego."""

    # MODIFICACIÓN: Añadimos nivel_dificultad como parámetro opcional
    def __init__(self, x, y, num_vidas, repartos_quitan_fallo, nivel_dificultad=None):
        # Coordenadas fijas para posicionamiento
        self.__x = x
        self.__y = y
        # Estadísticas del juego
        self.__fallos = 0
        self.__puntos = 0
        self.__entregas = 0
        self.__repartos_quitan_fallo = repartos_quitan_fallo
        self.__paquetes_en_juego = 0
        self.__num_vidas = num_vidas
        self.__ultimo_culpable = ""

        # MODIFICACIÓN: Lógica para texto del nivel
        self.__texto_nivel = ""
        if nivel_dificultad == FACIL:
            self.__texto_nivel = "FACIL"
        elif nivel_dificultad == MEDIO:
            self.__texto_nivel = "MEDIO"
        elif nivel_dificultad == EXTREMO:
            self.__texto_nivel = "EXTREMO"
        elif nivel_dificultad == CRAZY:
            self.__texto_nivel = "CRAZY"

    @property
    def fallos(self):
        """Devuelve el número de fallos"""
        return self.__fallos

    @property
    def puntos(self):
        """Devuelve la puntuación"""
        return self.__puntos

    @puntos.setter
    def puntos(self, valor):
        """Asigna puntuación con validación"""
        if valor >= 0:
            self.__puntos = valor
        else:
            raise ValueError("Los puntos no pueden ser negativos")

    @property
    def entregas(self):
        """Devuelve el número de entregas realizadas"""
        return self.__entregas

    @property
    def paquetes_en_juego(self):
        """Devuelve la cantidad de paquetes actualmente en las cintas"""
        return self.__paquetes_en_juego

    @paquetes_en_juego.setter
    def paquetes_en_juego(self, valor):
        """Asigna el número de paquetes en juego con validación"""
        if valor >= 0:
            self.__paquetes_en_juego = valor
        else:
            raise ValueError("Los paquetes en juego no pueden ser negativos")

    @property
    def num_vidas(self):
        """Devuelve el número total de vidas"""
        return self.__num_vidas

    @property
    def ultimo_culpable(self):
        """Devuelve el nombre del último trabajador que cometió un fallo"""
        return self.__ultimo_culpable

    def incrementar_paquetes_en_juego(self):
        """Aumenta en 1 el contador de paquetes en juego"""
        self.__paquetes_en_juego += 1

    def decrementar_paquetes_en_juego(self):
        """Disminuye en 1 el contador de paquetes en juego"""
        self.__paquetes_en_juego -= 1

    def incrementar_puntos(self):
        """Aumenta en 1 la puntuación"""
        self.__puntos += 1

    def apuntar_fallo(self, culpable=""):
        """Registra un fallo y guarda el nombre del culpable.
           Registra el nombre del trabajador que cometió el fallo"""
        self.__fallos = self.__fallos + 1
        self.__ultimo_culpable = culpable

    def restar_fallo(self):
        """Disminuye en 1 el contador de fallos (mínimo 0)"""
        self.__fallos = max(0, self.__fallos - 1)

    def apuntar_entrega(self):
        """Registra una entrega del camión.
           Aumenta puntos y entregas. Si corresponde, elimina un fallo."""
        self.__entregas += 1
        self.__puntos = self.__puntos + PUNTOS_POR_REPARTO
        if self.__entregas != None and self.__entregas > 0 and (self.__repartos_quitan_fallo != None) and (
                self.__entregas % self.__repartos_quitan_fallo == 0):
            self.restar_fallo()

    def dibujar(self):
        """Dibuja la información del marcador en pantalla (puntos, vidas, entregas y nivel de dificultad)"""
        pyxel.text(self.__x + 10, self.__y + 10, f"Puntos: {self.__puntos}", 9)
        pyxel.text(self.__x + 100, self.__y + 10, f"Vidas: {self.__num_vidas - self.__fallos}", 9)
        pyxel.text(self.__x + 180, self.__y + 10, f"Repartos: {self.__entregas}", 9)
        if self.__texto_nivel:
            pyxel.text(self.__x + 280, self.__y + 10, f"Nivel: {self.__texto_nivel}", 9)