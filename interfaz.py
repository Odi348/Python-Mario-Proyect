import pyxel
from constantes import FACIL, MEDIO, EXTREMO, CRAZY

class Boton:
    """Representa un botón clicable del menú de selección de dificultad."""
    def __init__(self, x, y, etiqueta):
        # Coordenadas fijas del botón
        self.__x = x
        self.__y = y
        self.__etiqueta = etiqueta

    @property
    def etiqueta(self):
        """Devuelve la etiqueta/dificultad del botón"""
        return self.__etiqueta

    def pulsado(self, x, y):
        """Verifica si un click está dentro del área del botón"""
        return self.__x < x < self.__x + 100 and self.__y < y < self.__y + 10

    def dibujar(self):
        """Dibuja el texto del botón en base a  su dificultad"""
        if self.__etiqueta == FACIL:
            pyxel.text(self.__x, self.__y, "FACIL", 5)
        elif self.__etiqueta == MEDIO:
            pyxel.text(self.__x, self.__y, "MEDIO", 5)
        elif self.__etiqueta == EXTREMO:
            pyxel.text(self.__x, self.__y, "EXTREMO", 5)
        elif self.__etiqueta == CRAZY:
            pyxel.text(self.__x, self.__y, "CRAZY", 5)