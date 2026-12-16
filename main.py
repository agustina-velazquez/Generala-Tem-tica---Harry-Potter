import pygame
from pygame import mixer
from paquete.funciones import *
from paquete.constantes import *

from paquete.complementarias import *
from paquete.categorias import *
from paquete.interfaz import * 

pygame.init()
mixer.init()

mixer.music.load("./recursos/sonidos/musica de fondo.mp3")
mixer.music.set_volume(0.5)
mixer.music.play(-1)

sonido_dados = mixer.Sound("./recursos/sonidos/lanzar dados.mp3")
sonido_dados.set_volume(0.6)

pantalla = pygame.display.set_mode((ANCHO, ALTO), pygame.RESIZABLE)
pygame.display.set_caption("Hogwarts - La Generala Mágica")

icono = pygame.image.load("./recursos/imagenes/icono.jpg")
pygame.display.set_icon(icono)

reloj = pygame.time.Clock()

nivel = cargar_nivel(RUTA_NIVELES)
estado = "menu"
ejecutar = True
nombre_jugador = ""
mensaje = ""
partida = None
entrada_nombre = ""

while ejecutar:

    reloj.tick(FPS)

    eventos = pygame.event.get()

    for evento in eventos:
        if evento.type == pygame.QUIT:
            ejecutar = False

        if estado == "menu":
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if BOTON_JUGAR.collidepoint(evento.pos):
                    partida = jugar_nueva_partida(nivel)
                    estado = "juego"
                    mensaje = "¡Que comience el juego!"
                elif BOTON_ESTADISTICAS.collidepoint(evento.pos):
                    estado = "estadisticas"
                elif BOTON_CREDITOS.collidepoint(evento.pos):
                    estado = "creditos"
                elif BOTON_SALIR.collidepoint(evento.pos):
                    ejecutar = False

        elif estado == "juego":
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if BOTON_MENU.collidepoint(evento.pos):
                    estado = "menu"

                elif partida["estado"] == "jugando":

                    for i, rect in enumerate(partida["rectangulos_dados"]):
                        if rect.collidepoint(evento.pos) and partida["tiros_realizados"] > 0:
                            partida["conservados"][i] = not partida["conservados"][i]
                            break

                    else:
                        if BOTON_TIRAR.collidepoint(evento.pos):
                            sonido_dados.play()

                            if partida["tiros_realizados"] < 3:
                                partida = tirar(partida)
                                mensaje = f"Tiro {partida["tiros_realizados"]} de 3"

                                if partida["generala_servida"]:
                                    partida["planilla"]["GENERALA"] = 100
                                    total = 0
                                    for puntaje in partida["planilla"].values():
                                        if puntaje != None:
                                            total += puntaje
                                    partida["puntos"] = total
                                    partida["estado"] = "nombre"
                                    mensaje = "¡¡¡GENERALA SERVIDA!!! ¡GANASTE!"
                                elif partida["tiros_realizados"] == 3:
                                    partida["estado"] = "elegir_categoria"

                elif partida["estado"] == "elegir_categoria":

                    for categoria, rect in partida["rectangulos_categorias"].items():
                        if rect.collidepoint(evento.pos):
                            puntos = calcular_puntos(partida["dados"], categoria)
                            partida["planilla"][categoria] = puntos
                            total = 0
                            for puntaje in partida["planilla"].values():
                                if puntaje != None:
                                    total += puntaje
                            partida["puntos"] = total
                            if verificar_planilla_completa(partida["planilla"]):
                                partida["estado"] = "nombre"
                                mensaje = "¡Completaste todas las categorias"
                            else:
                                partida = nuevo_turno(partida)
                                mensaje = "Categoria anotada. Siguiente turno!"
                            break

            if evento.type  == pygame.KEYDOWN and partida["estado"] == "nombre":
                if evento.key == pygame.K_BACKSPACE:
                    entrada_nombre = entrada_nombre[:-1]
                elif evento.key == pygame.K_RETURN and entrada_nombre.strip():
                    guardar_puntaje(RUTA_PUNTAJES, entrada_nombre.strip(), partida["puntos"])
                    estado = "menu"
                    entrada_nombre = ""
                    partida = None
                elif evento.unicode.isprintable()  and len(entrada_nombre) < 24:
                    entrada_nombre += evento.unicode

        elif estado == "estadisticas" or estado == "creditos":
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if BOTON_MENU.collidepoint(evento.pos):
                    estado = "menu"

    if estado == "menu":
        dibujar_menu(pantalla)
    elif estado == "juego" and partida != None:
        partida["rectangulos_dados"], partida["rectangulos_categorias"] = dibujar_juego(pantalla, partida, mensaje, entrada_nombre)
    elif estado == "estadisticas":
        dibujar_estadisticas(pantalla, leer_puntaje(RUTA_PUNTAJES))
    elif estado == "creditos":
        dibujar_creditos(pantalla)

    pygame.display.flip()

pygame.quit()


