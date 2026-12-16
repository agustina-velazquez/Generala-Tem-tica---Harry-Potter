import json

ORDEN_CATEGORIAS = ["1", "2", "3", "4", "5", "6", "ESCALERA", "FULL", "POKER", "GENERALA"]

def es_escalera(dados:list) -> bool:
    """Verifica si los dados forman una escalera

    Args:
        dados (list): lista con los valores enteros de los 5 dados.

    Returns:
        bool: True s i los dados forman una escalera, False en caso contrario
    """
    escalera = False

    if sorted(dados) == [1,2,3,4,5] or sorted(dados) == [2,3,4,5,6]:
        escalera = True

    return escalera

def calcular_cantidad(dados:list) -> tuple:
    """Calcula el numero de veces que aparece el 2, el 3, el 4 y el 5.

    Args:
        dados (list): lista con los valores enteros de los 5 dados.

    Returns:
        tuple: Tupla con valores booleanos
    """

    hay_dos = False
    hay_tres = False
    hay_cuatro = False
    hay_cinco = False

    for i in range(1,7):
        cantidad = dados.count(i)

        if cantidad == 5:
            hay_cinco = True
            break
        elif cantidad == 4:
            hay_cuatro = True
            break
        elif cantidad == 3:
            hay_tres = True
        elif cantidad == 2:
            hay_dos = True

    resultado = (hay_cinco, hay_cuatro, hay_tres and hay_dos)

    return resultado

def es_full(dados:list) -> bool:
    """Recibe una lista con los 5 dados y verifica si es Full.

    Args:
        dados (list): lista con los valores enteros de los 5 dados.

    Returns:
        bool: True si es full, False en caso contrario.
    """

    resultado = calcular_cantidad(dados)

    full = resultado[2]

    return full

def es_poker(dados:list) -> bool:
    """Verifica si los dados forman Poker

    Args:
        dados (list): lista con los valores enteros de los 5 dados.

    Returns:
        bool: True si es poker, False en caso contrario
    """

    resultado = calcular_cantidad(dados)

    pocker = resultado[1]

    return pocker

def es_generala(dados:list) -> bool:
    """Verifica si los dados forman Generala

    Args:
        dados (list): lista con los valores enteros de los 5 dados.

    Returns:
        bool: True si es Generala, False en caso contrario
    """

    resultado = calcular_cantidad(dados)

    generala = resultado[0]

    return generala


def calcular_puntos(dados:int, categoria:str) -> int:
    """Calcula el puntaje obtenido en una categoria segun la tirada de dados

    Args:
        dados (int): lista con los valores enteros de los 5 dados.
        categoria (str): Nombre de la categoria a evaluar

    Returns:
        int: Puntaje correspondiente a la categoria elegida
    """
    
    if categoria.isdigit():
        numero = int(categoria)
        return dados.count(numero) * numero
    
    elif categoria == "ESCALERA":
        if es_escalera(dados):
            return 20
        
    elif categoria == "FULL":
        if es_full(dados):
            return 30
        
    elif categoria == "POKER":
        if es_poker(dados):
            return 40
        
    elif categoria == "GENERALA":
        if es_generala(dados):
            return 50
        
    return 0


def crear_planilla() -> dict:
    """Crea la planilla de puntajes vacía con todas sus categorias

    Returns:
        dict: Cada clave es el nombre de una categoria, y su valor inicial es None
    """
    planilla = {}
    
    for categoria in ORDEN_CATEGORIAS:
        planilla[categoria] = None

    return planilla


def verificar_planilla_completa(planilla:dict) -> bool:
    """Verifica si cada clave de la planilla tiene un valor distinto de None

    Args:
        planilla (dict): Planilla de puntajes 

    Returns:
        bool: True si la planilla ya esta completa, False en caso contrario
    """
    for valor in planilla.values():
        if valor == None:
            return False

    return True


