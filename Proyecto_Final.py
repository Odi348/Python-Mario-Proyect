import pyxel
from marcador import Marcador
from camion import Camion
from paquetes import Paquete
from cinta import Cinta
from personajes import Trabajador
from interfaz import Boton
from constantes import *


class App:
    def __init__(self):
        # Pantalla del juego y mapa
        pyxel.init(600, 255, title=("MARIO BROS"))
        pyxel.load("tilemap.pyxres")
        pyxel.mouse(True)

        # Valores iniciales
        self.__anterior_marcador = 0
        self.__estado = ESTADO_MENU
        self.__nivel_dificultad = None
        self.__paquetes_minimos_en_juego = 1
        self.__cintas = []

        # Variables para la fase de descanso
        self.__timer_descanso = 0
        self.__DURACION_DESCANSO = 30 * 3  # 30 fps * 3 segundos

        # Lista para los botones del menu
        self.__botones = []
        opciones = [FACIL, MEDIO, EXTREMO, CRAZY]

        # Calculamos el centro
        # Ancho aproximado del texto "EXTREMO" = 40px, así que restamos la mitad (20)
        x_centro = (pyxel.width // 2) - 20 + 40

        # Altura total del bloque de botones (4 botones * 15px de separación)
        altura_bloque = len(opciones) * 15
        y_inicio = (pyxel.height // 2) - (
                    altura_bloque // 2) + 20  # El +20 es para bajarlo un poco por debajo del título

        for idx, dificultad in enumerate(opciones):
            # Creamos el botón con las coordenadas calculadas
            self.__botones.append(Boton(x_centro, y_inicio + idx * 15, dificultad))

        # Inicializamos los frames en donde aparace el jefe y game over, para luego poder "congelar" la pantalla
        self.__frame_aparece_jefe = 0
        self.__frame_aparece_game_over = 0
        pyxel.run(self.update, self.draw)

    #Metodos para __crear_almacen
    def __crear_cintas(self, config_usada, num_pisos, altura_piso_actual, posiciones_mario, posiciones_luigi):
        """Genera cintas y calculo de alturas"""
        # Cinta generadora
        cinta_salida_paquetes = Cinta(DATOS_SUELTA["x"], DATOS_SUELTA["y"], DATOS_SUELTA["largo"],
                                      DERECHA_A_IZQUIERDA, num_pisos - 1, self.__trabajador1, None, self.__marcador,
                                      es_generadora=True, es_ultima=False)
        self.__cintas.append(cinta_salida_paquetes)

        for n_piso in range(num_pisos):
            datos = config_usada.get(n_piso, {"x_roja": 170, "y_extra_roja": 4, "x_verde": 170, "y_extra_verde": 4,
                                              "largo": 26})
            x_r = datos.get("x_roja");
            y_extra_r = datos.get("y_extra_roja")
            x_v = datos.get("x_verde");
            y_extra_v = datos.get("y_extra_verde")
            largo = datos.get("largo")
            altura_base = num_pisos * altura_piso_actual - altura_piso_actual * n_piso - 2 * (
                    MARGEN_PISOS + ALTURA_CINTA)

            # Posiciones calculadas según cintas
            y_final_roja = altura_base + y_extra_r
            y_final_verde = altura_base + ALTURA_CINTA + GAP_ENTRE_CINTAS + y_extra_v

            # Guardamos estas posiciones calculadas por si acaso (para niveles difíciles)
            idx_logico = num_pisos - n_piso - 1
            posiciones_mario[idx_logico] = y_final_roja
            posiciones_luigi[idx_logico] = y_final_verde
            camion_obj = None
            es_la_ultima_cinta = False

            if n_piso == num_pisos - 1:
                camion_obj = self.__camion
                es_la_ultima_cinta = True

            # Crear cintas "intermedias"
            cinta_abajo = Cinta(x_v, y_final_verde, largo,
                                DERECHA_A_IZQUIERDA, idx_logico,
                                self.__trabajador2, camion_obj, self.__marcador,
                                es_ultima=es_la_ultima_cinta, es_generadora=False)
            self.__cintas.append(cinta_abajo)
            if n_piso < num_pisos - 1:
                cinta_arriba = Cinta(x_r, y_final_roja, largo,
                                     IZQUIERDA_A_DERECHA, idx_logico,
                                     self.__trabajador1, camion_obj, self.__marcador,
                                     es_ultima=False, es_generadora=False)
                self.__cintas.append(cinta_arriba)

    def __establecer_posiciones_personajes(self, num_pisos, posiciones_mario, posiciones_luigi):
        """Establece las posiciones de los personajes en cada piso, de acuerdo con el mapa del nivel"""
        if num_pisos == 3:  # Solo aplicamos esto en nivel FACIL y CRAZY (3 pisos)
            # MARIO
            posiciones_mario[0] = 100
            posiciones_mario[1] = 172
            posiciones_mario[2] = 210

            # LUIGI
            posiciones_luigi[0] = 76
            posiciones_luigi[1] = 125
            posiciones_luigi[2] = 205

        elif num_pisos == 4:
            # MARIO
            posiciones_mario[0] = 44  # Arriba del todo
            posiciones_mario[1] = 100  # Medio Alto
            posiciones_mario[2] = 172  # Medio Bajo
            posiciones_mario[3] = 210  # Abajo del todo

            # LUIGI
            posiciones_luigi[0] = 76  # Arriba del todo
            posiciones_luigi[1] = 125  # Medio Alto
            posiciones_luigi[2] = 157  # Medio Bajo
            posiciones_luigi[3] = 205  # Abajo del todo

        elif num_pisos == 5:
            # MARIO
            posiciones_mario[0] = 19
            posiciones_mario[1] = 44
            posiciones_mario[2] = 100
            posiciones_mario[3] = 172
            posiciones_mario[4] = 210

            # LUIGI
            posiciones_luigi[0] = 36
            posiciones_luigi[1] = 76
            posiciones_luigi[2] = 125
            posiciones_luigi[3] = 157
            posiciones_luigi[4] = 205

    def __establecer_configuracion_mapa(self, num_pisos):
        """En base al numero de pisos se establece la configuración del mapa"""
        if num_pisos == 3:
            config_usada = CONFIG_FACIL
        elif num_pisos == 4:
            config_usada = CONFIG_MEDIO
        elif num_pisos == 5:
            config_usada = CONFIG_EXTREMO
        else:
            config_usada = CONFIG_FACIL

        return config_usada

    def __crear_almacen(self, num_cintas, puntos_inc_paquetes_min, repartos_quitan_fallo, capacidad_camion):
        """Crea el almacen correspondiente al boton / nivel de dificultad escogido"""
        self.__puntos_inc_paquetes_min = puntos_inc_paquetes_min
        num_pisos = num_cintas // 2
        self.__fallos_antes = 0

        # Ajuste de altura base para cálculos de cintas
        if num_pisos >= 5:
            altura_piso_actual = 48
        else:
            altura_piso_actual = ALTURA_PISO

        # Inicializamos trabajadores (la posición Y inicial se corregirá al final de la función)
        self.__trabajador1 = Trabajador(440, 208, num_pisos, "Mario")
        self.__trabajador2 = Trabajador(135, 204, num_pisos, "Luigi")

        # Inicializamos el marcador, el camión y las cintas
        self.__marcador = Marcador(0, 0, NUM_VIDAS, repartos_quitan_fallo, self.__nivel_dificultad)
        self.__camion = Camion(20, 90, self.__marcador, capacidad_camion)
        self.__cintas = []

        # Diccionarios para alturas
        posiciones_mario = {}
        posiciones_luigi = {}

        config_usada = self.__establecer_configuracion_mapa(num_pisos)
        self.__crear_cintas(config_usada, num_pisos, altura_piso_actual, posiciones_mario, posiciones_luigi)
        self.__establecer_posiciones_personajes(num_pisos, posiciones_mario, posiciones_luigi)

        # Enviamos las alturas definitivas a los trabajadores
        self.__trabajador1.configurar_alturas(posiciones_mario)
        self.__trabajador2.configurar_alturas(posiciones_luigi)

        # Forzamos la posición inicial al piso de abajo para evitar saltos visuales
        self.__trabajador1.y = posiciones_mario[num_pisos - 1]
        self.__trabajador2.y = posiciones_luigi[num_pisos - 1]

        # Enlazar cintas
        for n_cinta in range(len(self.__cintas) - 1):
            self.__cintas[n_cinta].set_siguiente_cinta(self.__cintas[n_cinta + 1])

        # Configuración CRAZY
        if self.__nivel_dificultad == CRAZY:
            for cinta in self.__cintas:
                cinta.modo_loco = True
                cinta.cambiar_velocidad_loca()

    #Metodos para update
    def __ejecutar_estado_menu(self):
        """Estado menu"""
        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
            for b in self.__botones:
                if b.pulsado(pyxel.mouse_x, pyxel.mouse_y):
                    pyxel.load("sprites.pyxres")
        # Crea mapa con sus correspondientes caracteristicas dependiendo del nivel escogido
        if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
            for b in self.__botones:
                if b.pulsado(pyxel.mouse_x, pyxel.mouse_y):
                    self.__nivel_dificultad = b.etiqueta
                    if self.__nivel_dificultad == FACIL:
                        self.__crear_almacen(6, 50, 3, 8)
                    elif self.__nivel_dificultad == MEDIO:
                        self.__crear_almacen(8, 30, 5, 8)
                    elif self.__nivel_dificultad == EXTREMO:
                        self.__crear_almacen(10, 30, 5, 8)
                    elif self.__nivel_dificultad == CRAZY:
                        self.__crear_almacen(6, 20, None, 8)
                    self.__estado = ESTADO_EN_JUEGO

    def __manejar_movimiento_trabajadores(self):
        """Gestiona el movimiento de los trabajadores según el nivel de dificultad"""
        if self.__nivel_dificultad != CRAZY:
            if pyxel.btnp(pyxel.KEY_UP): self.__trabajador1.mover_piso_arriba()
            if pyxel.btnp(pyxel.KEY_DOWN): self.__trabajador1.mover_piso_abajo()
            if pyxel.btnp(pyxel.KEY_W): self.__trabajador2.mover_piso_arriba()
            if pyxel.btnp(pyxel.KEY_S): self.__trabajador2.mover_piso_abajo()
        else:
            if pyxel.btnp(pyxel.KEY_DOWN): self.__trabajador1.mover_piso_arriba()
            if pyxel.btnp(pyxel.KEY_UP): self.__trabajador1.mover_piso_abajo()
            if pyxel.btnp(pyxel.KEY_S): self.__trabajador2.mover_piso_arriba()
            if pyxel.btnp(pyxel.KEY_W): self.__trabajador2.mover_piso_abajo()

    def __activar_descanso(self):
        """Activa el estado de descanso y resetea el estado del juego"""
        self.__estado = ESTADO_DESCANSO
        self.__timer_descanso = self.__DURACION_DESCANSO
        self.__trabajador1.set_cansado(True)
        self.__trabajador2.set_cansado(True)
        for c in self.__cintas:
            c.limpiar_paquetes()
        self.__marcador.paquetes_en_juego = 0

    def __avanzar_cintas(self):
        """Procesa el avance de todas las cintas según la velocidad de cada nivel"""
        se_activa_descanso = False
        # reversed() se podria cambiar por una copia de la lista de cintas, y una llamada al metodo reverse()
        # Es necesario invertir porque si se hace al reves, se eliminan paquetes anteriores.
        for idx, cinta in enumerate(reversed(self.__cintas)):
            indice_original = len(self.__cintas) - 1 - idx
            resultado_reparto = False

            # Velocidades según nivel
            if self.__nivel_dificultad == FACIL:
                if pyxel.frame_count % FRAMES_1X == 0:
                    resultado_reparto = cinta.avanzar_paquetes()
            elif self.__nivel_dificultad == MEDIO:
                if (indice_original == 0) and (pyxel.frame_count % FRAMES_1X == 0):
                    resultado_reparto = cinta.avanzar_paquetes()
                elif (indice_original % 2 == 0) and (pyxel.frame_count % FRAMES_1X == 0):
                    resultado_reparto = cinta.avanzar_paquetes()
                elif (indice_original % 2 != 0) and (pyxel.frame_count % FRAMES_1_5X == 0):
                    resultado_reparto = cinta.avanzar_paquetes()
            elif self.__nivel_dificultad == EXTREMO:
                if (indice_original == 0) and (pyxel.frame_count % FRAMES_1X == 0):
                    resultado_reparto = cinta.avanzar_paquetes()
                elif (indice_original % 2 == 0) and (pyxel.frame_count % FRAMES_1_5X == 0):
                    resultado_reparto = cinta.avanzar_paquetes()
                elif (indice_original % 2 != 0) and (pyxel.frame_count % FRAMES_2X == 0):
                    resultado_reparto = cinta.avanzar_paquetes()
            elif self.__nivel_dificultad == CRAZY:
                if pyxel.frame_count % cinta.velocidad_frames == 0:
                    resultado_reparto = cinta.avanzar_paquetes()

            if resultado_reparto:
                se_activa_descanso = True

        if se_activa_descanso:
            self.__activar_descanso()

    def __gestionar_spawn_paquetes(self):
        """Gestiona la aparición de nuevos paquetes en la cinta generadora"""
        # Incrementar paquetes mínimos en juego según puntuación
        if (self.__marcador.puntos > 0) and (self.__marcador.puntos > self.__anterior_marcador) and (
                self.__marcador.puntos % self.__puntos_inc_paquetes_min == 0):
            self.__anterior_marcador = self.__marcador.puntos
            self.__paquetes_minimos_en_juego += 1

        # Spawn de paquetes para mantener el mínimo
        if self.__marcador.paquetes_en_juego < self.__paquetes_minimos_en_juego:
            self.__marcador.incrementar_paquetes_en_juego()
            self.__cintas[0].agregar_paquete(Paquete())

        # Spawn aleatorio adicional
        elif pyxel.rndf(0, 1) < 0.001:
            print("paquete al azar")
            self.__cintas[0].agregar_paquete(Paquete())

    def __verificar_game_over(self):
        """Verifica si hay fallos y cambia al estado correspondiente"""
        if self.__marcador.fallos > self.__fallos_antes:
            self.__frame_aparece_jefe = pyxel.frame_count
            self.__estado = ESTADO_JEFE
            self.__fallos_antes = self.__marcador.fallos

        if self.__marcador.fallos >= self.__marcador.num_vidas:
            self.__estado = ESTADO_GAME_OVER
            self.__frame_aparece_game_over = pyxel.frame_count

    def __ejecutar_estado_en_juego(self):
        """Estado de juego principal"""
        self.__manejar_movimiento_trabajadores()

        # El divisor común será el medio por el cual se van a regir las velocidades de las cintas
        if pyxel.frame_count % DIVISOR_COMUN == 0:
            self.__avanzar_cintas()
            self.__gestionar_spawn_paquetes()

        # Boss / Game Over
        self.__verificar_game_over()

    def __ejecutar_estado_descanso(self):
        """Estado de descanso después de completar un reparto"""
        self.__timer_descanso -= 1
        if self.__timer_descanso <= 0:
            self.__estado = ESTADO_JEFE  # Para que riña a los trabajadores antes de volver al juego
            self.__frame_aparece_jefe = pyxel.frame_count
            self.__trabajador1.set_cansado(False)
            self.__trabajador2.set_cansado(False)

    def __ejecutar_estado_game_over(self):
        """Estado de pantalla de Game Over"""
        # Esperamos 30 frames (1 seg) de seguridad para no saltarlo sin querer
        if pyxel.frame_count > self.__frame_aparece_game_over + 30:
            # Si pulsas Click o Espacio, vuelve al menú
            if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT) or pyxel.btnp(pyxel.KEY_SPACE):
                pyxel.load("tilemap.pyxres")
                self.__estado = ESTADO_MENU

    def __ejecutar_estado_jefe(self):
        """Estado donde aparece el jefe regañando"""
        # Esperamos 45 frames para realizar la animación del jefe y posteriormente que siga el juego
        if self.__frame_aparece_jefe + 45 == pyxel.frame_count:
            self.__estado = ESTADO_EN_JUEGO

    def update(self):
        """El juego se irá actualizando en base al estado en el que se encuentre"""
        if self.__estado == ESTADO_MENU:
            self.__ejecutar_estado_menu()
        elif self.__estado == ESTADO_EN_JUEGO:
            self.__ejecutar_estado_en_juego()
        elif self.__estado == ESTADO_DESCANSO:
            self.__ejecutar_estado_descanso()
        elif self.__estado == ESTADO_GAME_OVER:
            self.__ejecutar_estado_game_over()
        elif self.__estado == ESTADO_JEFE:
            self.__ejecutar_estado_jefe()

    #Metodos para el draw
    def __dibujar_fondo_nivel(self):
        """Dibuja el fondo correspondiente al nivel de dificultad"""
        if self.__nivel_dificultad == FACIL or self.__nivel_dificultad == CRAZY:
            pyxel.bltm(0, 0, 1, 0, 0, pyxel.width, pyxel.height)
        elif self.__nivel_dificultad == EXTREMO:
            pyxel.bltm(0, 0, 3, 0, 0, pyxel.width, pyxel.height)
        else:
            pyxel.bltm(0, 0, 2, 0, 0, pyxel.width, pyxel.height)

    def __dibujar_elementos_juego(self):
        """Dibuja todos los elementos del juego (cintas, trabajadores, camión, marcador)"""
        for cinta in self.__cintas:
            cinta.dibujar()
        self.__trabajador1.dibujar_trabajador1()
        self.__trabajador2.dibujar_trabajador2()
        self.__marcador.dibujar()
        self.__camion.dibujar()

    def __dibujar_menu(self):
        """Dibuja la pantalla del menú principal"""
        pyxel.cls(0)
        pyxel.bltm(0, 0, 0, 0, 0, pyxel.width, pyxel.height)
        # Sombra (dibujamos el texto en negro un pixel más abajo y a la derecha)
        pyxel.text(316, 86, "MARIO BROS", 0)
        pyxel.text(315, 85, "MARIO BROS", 9)
        pyxel.text(305, 70, "GAME AND WATCH", 0)

        for b in self.__botones:
            b.dibujar()

    def __dibujar_en_juego(self):
        """Dibuja la pantalla del estado de juego"""
        pyxel.cls(0)
        self.__dibujar_fondo_nivel()
        self.__dibujar_elementos_juego()

    def __dibujar_descanso(self):
        """Dibuja la pantalla del estado de descanso"""
        pyxel.cls(0)
        self.__dibujar_fondo_nivel()
        for cinta in self.__cintas:
            cinta.dibujar()
        self.__trabajador1.dibujar_trabajador1()
        self.__trabajador2.dibujar_trabajador2()
        self.__marcador.dibujar()

    def __dibujar_game_over(self):
        """Dibuja la pantalla de Game Over"""
        pyxel.cls(0)
        pyxel.text(pyxel.width // 2 - 20, pyxel.height // 2, "GAME OVER", 8)
        pyxel.text(pyxel.width // 2 - 30, pyxel.height // 2 + 10, f"Puntos: {self.__marcador.puntos}", 9)

    def __dibujar_jefe(self):
        """Dibuja la escena del jefe regañando al trabajador"""
        # 1. Limpiamos pantalla y dibujamos el fondo
        pyxel.cls(0)
        self.__dibujar_fondo_nivel()

        # 2. Dibujamos los elementos del escenario
        for cinta in self.__cintas:
            cinta.dibujar()
        self.__marcador.dibujar()
        self.__camion.dibujar()

        # 3. Determinamos quién falta
        culpable = self.__marcador.ultimo_culpable

        # 4. Hacemos que el jefe riña a los trabajadores para volver a trabajar
        # Si venimos de un descanso sin fallos, culpable será ""
        # Forzamos que sea "Mario" (o "Luigi") para que el jefe salga a gritar.
        if culpable == "":
            culpable = "Mario"
        # Si el culpable es Mario, dibujamos a Luigi en su puesto.
        # Si el culpable es Luigi, dibujamos a Mario en su puesto.
        if culpable == "Mario":
            self.__trabajador2.dibujar_trabajador2()
        elif culpable == "Luigi":
            self.__trabajador1.dibujar_trabajador1()

        # 5. Lógica de animación del Jefe
        idx_anim = (pyxel.frame_count // 10) % 2
        u_jefe = 32
        v_jefe = 0 if idx_anim == 0 else 16
        u_mario = 32;
        v_mario = 48 if idx_anim == 0 else 64
        u_luigi = 48;
        v_luigi = 48 if idx_anim == 0 else 64
        w = 16;
        h = 16

        if culpable == "Luigi":
            x_jefe = 120;
            y_jefe = 205
            x_luigi = x_jefe + 20;
            y_luigi = y_jefe
            pyxel.blt(x_jefe, y_jefe, 0, u_jefe, v_jefe, -w, h, 0)
            pyxel.blt(x_luigi, y_luigi, 0, u_luigi, v_luigi, -w, h, 0)
            pyxel.text(x_jefe, y_jefe - 10, "LUIGI!!", 8)

        elif culpable == "Mario":
            x_jefe = 500;
            y_jefe = 173
            x_mario = x_jefe - 30;
            y_mario = y_jefe
            pyxel.blt(x_jefe, y_jefe, 0, u_jefe, v_jefe, w, h, 0)
            pyxel.blt(x_mario, y_mario, 0, u_mario, v_mario, w, h, 0)
            pyxel.text(x_mario, y_mario - 10, "MARIO!!", 8)

    def draw(self):
        """Dibujar los objetos correspondientes de cada mapa en base a los estados"""
        if self.__estado == ESTADO_MENU:
            self.__dibujar_menu()
        elif self.__estado == ESTADO_EN_JUEGO:
            self.__dibujar_en_juego()
        elif self.__estado == ESTADO_DESCANSO:
            self.__dibujar_descanso()
        elif self.__estado == ESTADO_GAME_OVER:
            self.__dibujar_game_over()
        elif self.__estado == ESTADO_JEFE:
            self.__dibujar_jefe()


App()