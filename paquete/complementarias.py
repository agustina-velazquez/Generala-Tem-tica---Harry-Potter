import json

def cargar_nivel(ruta):
    with open(ruta, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_puntaje(ruta:str, nombre:str, puntos:int) ->None:

    with open(ruta, "a", encoding="utf-8") as archivo:

        linea = nombre + "," + str(puntos)
        archivo.write(linea + "\n")


def leer_puntaje(ruta: str) -> list:
    
    lista_jugadores = []

    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea != "":
                valores = linea.split(",")
                jugador = (valores[0], int(valores[1]))
                lista_jugadores.append(jugador)

    return lista_jugadores