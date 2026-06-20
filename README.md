# Python-Mario-Proyect
# Python Mario Project

Réplica del clásico **Game & Watch: Mario Bros. (1983)** desarrollada en **Python** con la biblioteca **Pyxel**.  
El proyecto recrea la mecánica original de transporte de paquetes entre cintas, incorporando además distintos niveles de dificultad, sistema de puntuación, gestión de vidas y una arquitectura basada en programación orientada a objetos.

## Descripción

En este juego, el jugador controla a **Mario** y **Luigi**, quienes deben coordinarse para mover paquetes entre distintas cintas transportadoras hasta completar la entrega final en el camión.  
El objetivo principal es evitar que los paquetes caigan al suelo mientras se mantiene el flujo de producción y reparto.

El proyecto ha sido diseñado como práctica de:

- Programación orientada a objetos
- Encapsulación y asociación entre clases
- Gestión de estados del juego
- Lógica de animaciones y sprites
- Diseño de mecánicas jugables con dificultad progresiva

## Características principales

- Réplica jugable inspirada en *Game & Watch: Mario Bros. (1983)*
- Desarrollo en **Python** usando **Pyxel**
- Control de **dos personajes**: Mario y Luigi
- **Cuatro niveles de dificultad**:
  - Fácil
  - Medio
  - Extremo
  - Crazy
- Sistema de:
  - puntuación
  - vidas
  - entregas
  - generación progresiva de paquetes
- Modo **Crazy** con controles invertidos y velocidades variables
- Gestión de estados del juego:
  - menú principal
  - partida en curso
  - descanso
  - aparición del jefe
  - game over
- Animaciones de personajes, camión y evolución visual de los paquetes

## Tecnologías utilizadas

- **Python**
- **Pyxel**

## Estructura del proyecto

```text
Proyecto Final/
├── Proyecto_Final.py
├── constantes.py
├── marcador.py
├── paquetes.py
├── personajes.py
├── camion.py
├── cinta.py
├── interfaz.py
├── sprites.pyxres
├── tilemap.pyxres
└── README.md
