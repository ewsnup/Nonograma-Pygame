import pygame
import os
import sys

current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(current_dir)

from modulos.logica.nonograma import nonogramas
from modulos.logica.funciones_nonograma import *
from modulos.logica.funciones_logica import seleccionar_nonograma_aleatorio
from modulos.menu.funciones_menu import *
from modulos.interfaz.recursos import *

def iniciar_juego():
    """Inicializa los módulos de pygame"""
    pygame.init()

def iniciar_sesion_jugador() -> str | None:
    """
    Maneja el inicio de sesión del jugador en Pygame
    Retorna: 
    str | None: None si se cancela, o el nombre del jugador
    """
    iniciar_juego()
    recursos = cargar_recursos_menu()
    nombres_ventanas("Nonograma - Bienvenida")
    pantalla = recursos["pantalla"]
    fuente_titulo = recursos["fuente_titulo"] 
    fuente_normal = recursos["fuente_normal"] 
    
    reproducir_sonido(recursos["musica_menu"], loop=True)

    ejecucion = True
    nombre_jugador = ""
    
    while ejecucion:
        mostrar_imagen(pantalla, recursos["fondo"], posicion=(0, 0), escala=None)
        
        escribir_texto(pantalla, "¡BIENVENIDO A NONOGRAMA!", fuente_titulo, 
                      (368, 200), centrado=True, color=COLORES["menu"], sombra=True)
        
        escribir_texto(pantalla, "Presiona S para jugar o N para salir", fuente_normal, 
                      (368, 300), centrado=True, color=COLORES["menu"])
        
        pygame.display.flip()
        
        eventos = pygame.event.get()
        ejecucion = manejar_eventos_salida(ejecucion, eventos, teclas_cerrar=[pygame.QUIT])

        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_s:
                    nombre_jugador = solicitar_nombre_jugador(pantalla, recursos)
                    if nombre_jugador:
                        mostrar_instrucciones_juego(pantalla, nombre_jugador)
                        return nombre_jugador  
                    else:
                        return None 
                elif evento.key == pygame.K_n:
                    ejecucion = False
                    return None 
    
    return None

def mostrar_menu_principal() -> int:
    """Muestra el menú principal con navegación por mouse
    Retorna: un entero con la opción seleccionada"""
    recursos_menu = cargar_recursos_menu()
    pantalla = recursos_menu["pantalla"]
    fuente_titulo = recursos_menu["fuente_titulo"]  
    fuente_botones = recursos_menu["fuente_botones"] 
    fondo_menu = recursos_menu["fondo"]
    boton_jugar = recursos_menu["boton_jugar"]
    boton_ranking = recursos_menu["boton_ranking"]
    boton_salir = recursos_menu["boton_salir"]
    
    nombres_ventanas("Nonograma - Menú Principal")
    
    opcion_seleccionada = 0
    mouse_pos_anterior = (0, 0) 
    
    while True:
        mouse_pos = pygame.mouse.get_pos()
        
        mouse_movio = (mouse_pos != mouse_pos_anterior)
        mouse_pos_anterior = mouse_pos
        
        mostrar_imagen(pantalla, fondo_menu, posicion=(0, 0), escala=None)
        
        escribir_texto(pantalla, "NONOGRAMA", fuente_titulo, 
                      (368, 120), centrado=True, color=COLORES["menu"], sombra=True)
        
        for i, (boton, texto) in enumerate([
            (boton_jugar, "JUGAR"),
            (boton_ranking, "RANKING"), 
            (boton_salir, "SALIR")
        ]):
            if boton.collidepoint(mouse_pos):
                if mouse_movio:
                    opcion_seleccionada = i + 1
            
            color_normal = COLORES["boton_normal"]
            color_seleccionado = COLORES["boton_hover"]
            color_actual = color_seleccionado if (opcion_seleccionada == i+1 or boton.collidepoint(mouse_pos)) else color_normal
            
            dibujar_rect(pantalla, color_actual, boton, border_radius=12)
            dibujar_rect(pantalla, COLORES["blanco"], boton, 2, border_radius=12)
            escribir_texto(pantalla, texto, fuente_botones, boton.center, 
                          centrado=True, color=COLORES["boton_texto"])
        
        escribir_texto(pantalla, "Haz clic en una opción", 
                      cargar_fuente(tamaño=16), (368, 480), centrado=True, color=COLORES["negro"])
        
        pygame.display.flip()
        
        eventos = pygame.event.get()

        for evento in eventos:
            if evento.type == pygame.QUIT:
                return 3
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if boton_jugar.collidepoint(evento.pos):
                    return 1
                elif boton_ranking.collidepoint(evento.pos):
                    return 2
                elif boton_salir.collidepoint(evento.pos):
                    return 3

def ejecutar_opcion_menu(opcion: int, nombre_jugador: str) -> bool | None:
    """Ejecuta la opción seleccionada del menú
    Retorna:
    bool: True para continuar en el menú, False para salir
    """
    if opcion == 1:
        nonograma = seleccionar_nonograma_aleatorio(nonogramas)
        
        if nonograma is None:
            mostrar_mensaje_error("No hay nonogramas disponibles")
            return True
        else:
            iniciar_juego_nonograma(nonograma, nombre_jugador)
            return True      
    elif opcion == 2:
        mostrar_ranking_pygame()
        return True
    elif opcion == 3:
        pygame.quit()
        return False

def ejecutar_aplicacion():
    """Función principal que ejecuta el flujo completo de la aplicación"""
    nombre_jugador = iniciar_sesion_jugador()
    
    if not nombre_jugador:
        pygame.quit()
        return
    
    continuar_en_menu = True
    while continuar_en_menu:
        opcion = mostrar_menu_principal()
        continuar_en_menu = ejecutar_opcion_menu(opcion, nombre_jugador)