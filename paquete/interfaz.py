import pygame
from paquete.constantes import *

BOTON_JUGAR = pygame.Rect(300, 330, 200, 55)
BOTON_ESTADISTICAS = pygame.Rect(300, 405, 200, 55)
BOTON_CREDITOS = pygame.Rect(300, 480, 200, 55)
BOTON_SALIR = pygame.Rect(300, 555, 200, 55)
BOTON_TIRAR = pygame.Rect(300, 722, 200, 55)
BOTON_MENU = pygame.Rect(25, 25, 125, 42)

RUTAS_IMAGENES = {1: "./recursos/imagenes/harry potter.jpg",
                  2: "./recursos/imagenes/hermione granger.jpg",
                  3: "./recursos/imagenes/ron weasley.jpg",
                  4: "./recursos/imagenes/sirius black.jpg",
                  5: "./recursos/imagenes/remus lupin.jpg",
                  6: "./recursos/imagenes/peter pettigrew.jpg"}

IMAGENES_DADOS = {}

def escribir_texto(pantalla, contenido:str, tam:int, color:tuple, centro:tuple, negrita:bool=False) -> None:
    """Muestra una cadena de texto centrada en una coordenada

    Args:
        pantalla (_type_): Superficie donde se dibuja el texto
        contenido (str): Texto que se va a mostrar
        tam (int): Tamaño de la fuente
        color (tuple): Color de la fuente
        centro (tuple): Coordenadas (x,y) del punto central del texto
        negrita (bool, optional): Estilo negrita
    """
    fuente = pygame.font.SysFont("georgia", tam, bold=negrita)
    imagen = fuente.render(str(contenido), True, color)
    pantalla.blit(imagen, imagen.get_rect(center=centro))

def crear_boton(pantalla, rect, etiqueta:str, color:tuple=DORADO):
    """Dibuja un boton rectangular con borde redondeado y texto centrado

    Args:
        pantalla (_type_): Superficie donde se dibuja el boton
        rect (_type_): Rectangulo que define la posicion y el tamaño del boton
        etiqueta (str): Texto que se muestra dentro del boton
        color (tuple, optional): Tupla con el color de relleno del boton
    """
    pygame.draw.rect(pantalla, color, rect, border_radius=9)
    pygame.draw.rect(pantalla, BORDE, rect, 3, border_radius=9)
    escribir_texto(pantalla, etiqueta, 22, AZUL_OSCURO, rect.center, True)

def rellenar_fondo(pantalla):
    """Dibuja el fondo azul de la pantalla con un marco dorado decorativo

    Args:
        pantalla (_type_): Superficie donde se dibuja el fondo
    """
    pantalla.fill(AZUL_OSCURO)
    pygame.draw.rect(pantalla, DORADO, (12, 12, 776, 776), 3, border_radius=18)
    for x, y in [(55,80),(730,90),(80,700),(720,700),(400,45)]:
        pygame.draw.circle(pantalla, DORADO, (x,y), 3)

def dibujar_menu(pantalla):
    """Dibuja la pantalla del menú principal, con el título y los botones

    Args:
        pantalla (_type_): Superficie donde se dbuja el menú
    """
    rellenar_fondo(pantalla)
    escribir_texto(pantalla, "HOGWARTS", 54, DORADO, (400,150), True)
    escribir_texto(pantalla, "LA GENERALA MAGICA", 26, BLANCO, (400,220))
    for rect, etiqueta in [(BOTON_JUGAR,"JUGAR"),(BOTON_ESTADISTICAS,"ESTADISTICAS"),
                           (BOTON_CREDITOS,"CREDITOS"),(BOTON_SALIR,"SALIR")]:
        crear_boton(pantalla, rect, etiqueta)
    

def obtener_imagen_dado(valor:int):
    """Carga y escala la imagen correspondiente al valor del dado

    Args:
        valor (int): Numero de la cara del dado

    Returns:
        _type_: Superficie con la imagen del personaje asociado a su valor
    """
    if valor not in IMAGENES_DADOS:
        imagen =  pygame.image.load(RUTAS_IMAGENES[valor])
        IMAGENES_DADOS[valor] = pygame.transform.scale(imagen, (95,95))
    return IMAGENES_DADOS[valor]

def dibujar_dado(pantalla, x:int, y:int, valor:int, conservado:bool, simbolos:list):
    """Dibuja un dado en la pantalla, con su imagen, valor y borde

    Args:
        pantalla (_type_): Superficie donde se dibuja el dado
        x (int): Coordenada horizontal de la esquina superior izquierda del dado
        y (int): Coordenada vertical de la esquina superior izquierda del dado
        valor (int): Numero del dado
        conservado (bool): True si esta bloqueado, False si esta libre para volver a tirarse
        simbolos (list): Lista con los nombres de los 6 personajes

    Returns:
        _type_: Rectangulo para detectar clics sobre el dado
    """
    rect = pygame.Rect(x,y,105,105)
    pygame.draw.rect(pantalla, BLANCO, rect, border_radius=13)
    
    if valor == 0:
        escribir_texto(pantalla, "?", 48, AZUL_OSCURO, rect.center, True)
    else:
        imagen = obtener_imagen_dado(valor)
        pantalla.blit(imagen, (x+5, y+5))

        centro_numero = (x+84, y+84)
        pygame.draw.circle(pantalla, AZUL_OSCURO, centro_numero, 14)
        pygame.draw.circle(pantalla, DORADO, centro_numero, 14, 2)
        escribir_texto(pantalla, str(valor), 16, DORADO, centro_numero, True)

    if conservado:
        pygame.draw.rect(pantalla, DORADO, rect, 5, border_radius=13)
    else:
        pygame.draw.rect(pantalla, BORDE, rect, 5, border_radius=13)

    return rect

def dibujar_juego(pantalla, partida:dict, mensaje:str, entrada_nombre:str) ->tuple:
    """Dibuja la pantalla principal del juego con los dados, botones y planilla de categorias

    Args:
        pantalla (_type_): Superficie donde se dibuja el juego
        partida (dict): Diccionario con el estado aactual de la partida
        mensaje (str): Texto con el estado del turno
        entrada_nombre (str): Nombre del jugador al finalizar la partida

    Returns:
        tuple: tupla con la la lista de rectangulos de los dados, y el diccionario de rectangulos de las categorias disponibles para anotar
    """
    rellenar_fondo(pantalla)
    escribir_texto(pantalla, "LA GENERALA MAGICA", 34, DORADO, (400,75), True)
    crear_boton(pantalla, BOTON_MENU, "MENU")
    escribir_texto(pantalla, f"Puntaje: {partida['puntos']}", 22, BLANCO, (650,45))
    escribir_texto(pantalla, f"Tiros: {partida['tiros_realizados']} / 3", 22, BLANCO, (400,155))
    escribir_texto(pantalla, mensaje, 17, DORADO, (400,195))
    rectangulos_dados = []
    for i in range(5):
        rectangulos_dados.append(dibujar_dado(
            pantalla, 75+i*130, 230, partida["dados"][i],
            partida["conservados"][i], partida["simbolos"]))
    if partida["estado"] == "jugando":
        crear_boton(pantalla, BOTON_TIRAR, "TIRAR DADOS")
        escribir_texto(pantalla, "Clic en un dado para conservarlo o liberarlo", 16, BLANCO, (400,365))
    rectangulos_categorias = {}
    escribir_texto(pantalla, "PLANILLA DE PUNTAJES", 23, DORADO, (400,445), True)
    nombres = {"1":"Harry","2":"Hermione","3":"Ron","4":"Sirius","5":"Remus","6":"Peter",
               "ESCALERA":"Escalera","FULL":"Full","POKER":"Póker","GENERALA":"Generala"}
    for i, categoria in enumerate(partida["planilla"]):
        columna = i // 5
        fila = i % 5
        rect = pygame.Rect(100+columna*320, 480+fila*48, 280, 39)
        valor = partida["planilla"][categoria]

        if valor != None:
            etiqueta = nombres[categoria] + f" : {valor}"
            color = VERDE
        else: 
            etiqueta = nombres[categoria] + " : -"
            color = DORADO
        
        pygame.draw.rect(pantalla, color, rect, border_radius=6)
        escribir_texto(pantalla, etiqueta, 17, BLANCO if valor is not None else AZUL_OSCURO, rect.center)
        if valor is None and partida["estado"] == "elegir_categoria":
            rectangulos_categorias[categoria] = rect
    if partida["estado"] == "elegir_categoria":
        escribir_texto(pantalla, "Elegí una categoría disponible para anotar", 17, DORADO, (400,745))
    if partida["estado"] == "nombre":
        pygame.draw.rect(pantalla, BLANCO, (170,700,460,45), border_radius=6)
        escribir_texto(pantalla, f"Nombre: {entrada_nombre}", 19, AZUL_OSCURO, (400,722))
        escribir_texto(pantalla, "Escribí tu nombre y presioná ENTER para guardar", 15, DORADO, (400,770))
    return rectangulos_dados, rectangulos_categorias

def dibujar_estadisticas(pantalla, puntajes:list) -> None:
    """Dibuja la pantalla del Salon de la Fama con los puntajes registrados

    Args:
        pantalla (_type_): Superficie donde se dibujan las estadisticas
        puntajes (list): Lista de tuplas (nombre,puntos) leidas del archivo CSV de puntajes
    """
    rellenar_fondo(pantalla); crear_boton(pantalla, BOTON_MENU, "MENU")
    escribir_texto(pantalla, "SALON DE LA FAMA", 38, DORADO, (400,130), True)
    if not puntajes:
        escribir_texto(pantalla, "Todavía no hay puntajes guardados", 22, BLANCO, (400,300))
    for i, (nombre, puntos) in enumerate(puntajes):
        escribir_texto(pantalla, f"{i+1}. {nombre}  —  {puntos} puntos", 22, BLANCO, (400,210+i*43))

def dibujar_creditos(pantalla) -> None:
    """Dibuja la pantalla en donde se muestran los Creditos

    Args:
        pantalla (_type_): Superficie donde se dibujan los creditos
    """
    rellenar_fondo(pantalla); crear_boton(pantalla, BOTON_MENU, "MENU")
    escribir_texto(pantalla, "CREDITOS", 42, DORADO, (400,150), True)
    escribir_texto(pantalla, "La Generala Mágica - temática Harry Potter", 21, BLANCO, (400,260))
    escribir_texto(pantalla, "Materia: Programación I - UTN", 20, BLANCO, (400,370))
    escribir_texto(pantalla, "Desarrollado por: Agustina Selena Velazquez", 20, BLANCO, (400,315))
    escribir_texto(pantalla, "Docentes: - ", 20, BLANCO, (400,425))
    escribir_texto(pantalla, "Carrera: Tecnicatura Universitaria en Programación", 20, BLANCO, (400,480))
    escribir_texto(pantalla, "Contacto: velazquezagus00@gmail.com", 20, BLANCO, (400,535))
    escribir_texto(pantalla, "Dedicatoria: Para Pao.", 20, BLANCO, (400,590))
    
