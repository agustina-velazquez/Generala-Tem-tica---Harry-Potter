import json

def cargar_nivel(ruta:str) -> dict:
    """Carga los datos de configuracion del nivel desde un archivo JSON

    Args:
        ruta (str): Ruta al archivo JSON que contiene la configuracion del nivel

    Returns:
        _type_: Diccionario con el nombre del nivel, simbolos, categorias y puntajes
    """
    with open(ruta, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_puntaje(ruta:str, nombre:str, puntos:int) ->None:
    """Guarda el nombre y el puntaje obtenido por un jugador en el archivo CSV

    Args:
        ruta (str): Ruta al archivo CSV
        nombre (str): Nombre del jugador
        puntos (int): Puntaje total de la partida
    """

    with open(ruta, "a", encoding="utf-8") as archivo:

        linea = nombre + "," + str(puntos)
        archivo.write(linea + "\n")


def leer_puntaje(ruta: str) -> list:
    """Lee los puntajes guardados del CSV

    Args:
        ruta (str): Ruta al archivo CSV

    Returns:
        list: Lista de tuplas con el formato (nombre, puntos)
    """
    
    lista_jugadores = []

    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea != "":
                valores = linea.split(",")
                jugador = (valores[0], int(valores[1]))
                lista_jugadores.append(jugador)

    return lista_jugadores