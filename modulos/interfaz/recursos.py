import pygame
import os

RUTA_BASE = os.path.join(os.path.dirname(__file__), "efectos", "imagenes", "sonido")

COLORES = {

    "menu": (101, 78, 237), #violeta
    "pedir_nombre": (180, 174, 232), #lavanda
    "nombre": (232, 209, 174), #naranjita
    "fondo": (104, 92, 209), #lavanda oscuro
    "hambur": (110, 76, 64), #marron

    # Colores neutros
    "blanco": (255, 255, 255),
    "negro": (0, 0, 0),
    
    # Colores para botones
    "boton_normal": (180, 174, 232),
    "boton_hover": (101, 78, 237),
    "boton_texto": (255, 255, 255),
    
    # Colores para fondos
    "fondo_claro": (245, 245, 245),
    "fondo_oscuro": (44, 62, 80)
}

def cargar_fuente(tamaño=40, fuente=None, negrita=True):
    """Función para cargar una fuente de letra."""
    
    if not pygame.get_init():
        pygame.init()
    
    if fuente and os.path.exists(os.path.join(RUTA_BASE, "fuentes", fuente)):
        fuente_ruta = os.path.join(RUTA_BASE, "fuentes", fuente)
        font = pygame.font.Font(fuente_ruta, tamaño)
    else:
        font = pygame.font.SysFont('arial', tamaño)
    
    font.set_bold(negrita)
    return font

def escribir_texto(pantalla, texto, fuente, posicion, color=(0, 0, 0), borde=0, color_borde=(0,0,0), centrado=False, sombra=False):
    """Función para escribir texto"""
    
    superficie = fuente.render(texto, True, color)
    
    if centrado:
        rect = superficie.get_rect(center=posicion)
    else:
        rect = superficie.get_rect(topleft=posicion)
    pantalla.blit(superficie, rect)

def nombres_ventanas(texto):
    """Cambia el nombre de las ventanas"""
    pygame.display.set_caption(texto)

def dibujar_rect(pantalla, color, rect, grosor=0, border_radius=0):
    """Función para dibujar rects en la pantalla."""
    pygame.draw.rect(pantalla, color, rect, grosor, border_radius=border_radius)

def mostrar_imagen(pantalla, imagen, posicion, escala):
    """Función para mostrar una imagen en la pantalla."""
    if escala:
        imagen = pygame.transform.scale(imagen, escala)
    pantalla.blit(imagen, posicion)

def crear_pantalla(ancho, alto):
    """Función para crear una ventana de dimensiones personalizadas."""
    return pygame.display.set_mode((ancho, alto))


def cargar_recursos_menu() -> dict:
    """Función para cargar los recursos del menú principal"""
    
    fondo_original = pygame.image.load(os.path.join(RUTA_BASE, "..", "..", "..", "imagenes", "fondo_menu.jpeg"))
    fondo = pygame.transform.scale(fondo_original, (736, 551))

    fuente_titulo = cargar_fuente(tamaño=42, fuente="impact", negrita=True)
    fuente_botones = cargar_fuente(tamaño=28, fuente="verdana", negrita=True)
    fuente_normal = cargar_fuente(tamaño=24, fuente="arial", negrita=False)
    
    musica_menu_path = os.path.join(RUTA_BASE, "..", "..", "..", "sonido", "musica.mp3")
    musica_menu = musica_menu_path if os.path.exists(musica_menu_path) else None
    
    pantalla = crear_pantalla(736, 551)
    
    boton_ancho, boton_alto = 280, 65
    centro_x = 736 // 2
    inicio_y = 180
    
    boton_jugar = pygame.Rect(centro_x - boton_ancho//2, inicio_y, boton_ancho, boton_alto)
    boton_ranking = pygame.Rect(centro_x - boton_ancho//2, inicio_y + 90, boton_ancho, boton_alto)
    boton_salir = pygame.Rect(centro_x - boton_ancho//2, inicio_y + 180, boton_ancho, boton_alto)
    
    return {
        "fondo": fondo, 
        "fuente_titulo": fuente_titulo,
        "fuente_botones": fuente_botones,
        "fuente_normal": fuente_normal,
        "pantalla": pantalla, 
        "boton_jugar": boton_jugar, 
        "boton_ranking": boton_ranking,
        "boton_salir": boton_salir,
        "musica_menu": musica_menu
    }

def cargar_recursos_instrucciones() -> dict:
    """Función para cargar los recursos de la pantalla de instrucciones"""

    fondo_original = pygame.image.load(os.path.join(RUTA_BASE, "..", "..", "..", "imagenes", "fondo_instrucciones.jpeg"))
    fondo_instrucciones = pygame.transform.scale(fondo_original, (736, 551))

    fuente_titulo = cargar_fuente(tamaño=36, fuente="impact", negrita=True)
    fuente_subtitulo = cargar_fuente(tamaño=22, fuente="verdana", negrita=True)
    fuente_texto = cargar_fuente(tamaño=18, fuente="arial", negrita=False)
    
    return {
        "fondo_instrucciones": fondo_instrucciones,
        "fuente_titulo": fuente_titulo,
        "fuente_subtitulo": fuente_subtitulo,
        "fuente_texto": fuente_texto
    }

def cargar_recursos_nonograma() -> dict:
    """Función para cargar los recursos del juego Nonograma"""

    fondo_original = pygame.image.load(os.path.join(RUTA_BASE, "..", "..", "..", "imagenes", "fondo_nonograma.jpeg"))
    fondo_tablero = pygame.transform.scale(fondo_original, (736, 551))

    fuente_titulo = cargar_fuente(tamaño=36, fuente="verdana", negrita=True)        
    fuente_info = cargar_fuente(tamaño=20, fuente="arial", negrita=False)           
    fuente_pistas = cargar_fuente(tamaño=24, fuente="courier", negrita=True)        
    fuente_controles = cargar_fuente(tamaño=18, fuente="arial", negrita=False)  

    nonograma_musica_path = os.path.join(RUTA_BASE, "..", "..", "..", "sonido", "musica.mp3")
    nonograma_musica = nonograma_musica_path if os.path.exists(nonograma_musica_path) else None
    
    return {
        "fondo_tablero": fondo_tablero,
        "fuente_titulo": fuente_titulo,
        "fuente_info": fuente_info,
        "fuente_pistas": fuente_pistas,
        "fuente_controles": fuente_controles,
        "nonograma_musica": nonograma_musica,
        "celda_size": 25,
        "margen_x": 100,
        "margen_y": 80
    }

def cargar_recursos_puntajes() -> dict:
    """Función para cargar los recursos de la pantalla de puntajes"""

    fondo_puntaje = pygame.image.load(os.path.join(RUTA_BASE, "..", "..", "..", "imagenes", "fondo_puntaje.jpeg"))
    fondo_puntaje = pygame.transform.scale(fondo_puntaje, (736, 552))

    pantalla = crear_pantalla(736, 552)

    musica_menu_path = os.path.join(RUTA_BASE, "..", "..", "..", "sonido", "musica.mp3")
    musica_menu = musica_menu_path if os.path.exists(musica_menu_path) else None

    fuente_titulo = cargar_fuente(tamaño=36, fuente="impact", negrita=True)
    fuente_lista = cargar_fuente(tamaño=20, fuente="verdana", negrita=False)
    
    return {
        "fondo_puntaje": fondo_puntaje, 
        "fuente_titulo": fuente_titulo,
        "fuente_lista": fuente_lista,
        "pantalla": pantalla, 
        "musica_menu": musica_menu
    }

def reproducir_sonido(archivo, tiempo_ms=None, loop=False):
    """Función para reproducir archivos mp3."""
    
    pygame.mixer.init()
    pygame.mixer.music.load(archivo)
    if loop:
        pygame.mixer.music.play(-1)
    else:
        pygame.mixer.music.play()
    if tiempo_ms:
        pygame.time.delay(tiempo_ms)
        pygame.mixer.music.stop()

