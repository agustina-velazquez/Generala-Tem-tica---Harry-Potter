import random
from paquete.categorias import *

def tirar_dados(cantidad_dados:int) -> list:
    """Genera una lista aleatoria de dados

    Args:
        cantidad_dados (int): Numero de dados que se van a lanzar

    Returns:
        list: Dados luego del lanzamiento
    """

    dados = []

    for i in range(cantidad_dados):
        dados.append(random.randint(1,6))

    return dados

def jugar_nueva_partida(nivel:dict) -> dict:
    """Crea el diccionario para una nueva apartida.

    Args:
        nivel (dict): Diccionario con la configuracion del nivel

    Returns:
        dict: Diccionario con todos los datos iniciales de la partida
    """
    return {
        "planilla": crear_planilla(),
        "dados": [0, 0, 0, 0, 0],
        "conservados": [False, False, False, False, False],
        "tiros_realizados": 0,
        "puntos": 0,
        "estado": "jugando",
        "generala_servida": False,
        "rectangulos_dados": [],
        "rectangulos_categorias": {},
        "simbolos": nivel.get("simbolos", ["Harry", "Hermione", "Ron", "Sirius", "Remus", "Peter"])
    }

def tirar(partida:dict) -> dict:
    """Lanza los dados que no estan bloqueados. Verifica si se obtuvo generala servida en el primer tiro.

    Args:
        partida (dict): Diccionario con el estado actual de la partida

    Returns:
        dict: Diccionario de la partida actualizado luego del lanzamiento
    """

    if partida["tiros_realizados"] == 0:
        partida["dados"] = tirar_dados(5)
    else:
        for i in range(5):
            if partida["conservados"][i] == False:
                partida["dados"][i] = tirar_dados(1)[0]

    partida["tiros_realizados"] += 1
    partida["generala_servida"] = (partida["tiros_realizados"] == 1 and len(set(partida["dados"])) == 1)

    return partida

def nuevo_turno(partida:dict) -> dict:
    """Reinicia los dados, los bloqueados y  los tiros para comenzar un nuevo turno

    Args:
        partida (dict): Diccionario con el estado actual de la partida

    Returns:
        dict: Diccionario de la partida para el siguiente turno
    """

    partida["dados"] = [0, 0, 0, 0, 0]
    partida["conservados"] = [False, False, False, False, False]
    partida["tiros_realizados"] = 0
    partida["estado"] = "jugando"
    partida["generala_servida"] = False

    return partida
