import pygame
from modulos.jugador import *
from modulos.logica import *
from modulos.interfaz.recursos import *

def iniciar_juego_nonograma(nonograma: dict, nombre_jugador: str) -> bool | None:
    """
    Inicia la interfaz visual del juego de nonograma en Pygame
    Parametros:
    nonograma: Diccionario con información del nonograma
    nombre_jugador: Nombre del jugador
    Retorna:
    bool | None: Estado de ejecución o None si no hay nonograma
    """
    if not nonograma:
        return
    
    recursos = cargar_recursos_nonograma()
    pantalla = crear_pantalla(736, 551)
    nombres_ventanas(f"Nonograma - {nonograma['nombre']}")
    
    tiempo_inicio = pygame.time.get_ticks()
    vidas = 3
    errores = {}
    penalizacion_activa = False
    juego_completado = False
    
    grid = crear_nonograma_vacio(8, 8)
    
    if recursos["nonograma_musica"]:
        reproducir_sonido(recursos["nonograma_musica"], loop=True)
    
    ejecucion = True
    while ejecucion:
        tiempo_actual = pygame.time.get_ticks()
        tiempo_transcurrido = (tiempo_actual - tiempo_inicio) // 1000
        
        if not juego_completado:
            vidas, penalizacion_activa = procesar_errores_tiempo_real(errores, tiempo_actual, vidas)
        
        dibujar_interfaz_juego(pantalla, grid, nonograma, recursos, nombre_jugador, vidas, tiempo_transcurrido, errores, tiempo_actual)
        
        eventos = pygame.event.get()
        ejecucion = manejar_eventos_salida(ejecucion, eventos, teclas_cerrar=[pygame.QUIT])
        
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    ejecucion = False
                elif evento.key == pygame.K_s and not juego_completado:
                    resultado = verificar_y_guardar_solucion(grid, nonograma, nombre_jugador, tiempo_transcurrido)
                    if resultado:
                        juego_completado = True
                        pygame.time.wait(2000)
                        ejecucion = False
                elif evento.key == pygame.K_r and not juego_completado:
                    grid = crear_nonograma_vacio(8, 8)
                    errores.clear()
                    vidas = 3
                    tiempo_inicio = pygame.time.get_ticks()
            
            elif evento.type == pygame.MOUSEBUTTONDOWN and not juego_completado:
                if not penalizacion_activa:
                    procesar_clic_celda(evento, grid, nonograma, pantalla, errores, tiempo_actual)
                else:
                    pass

        if vidas <= 0 and not juego_completado:
            mostrar_pantalla_game_over(pantalla, nombre_jugador, tiempo_transcurrido)
            ejecucion = False
        
        pygame.display.flip()
        pygame.time.Clock().tick(60)
    
    pygame.quit()
    return ejecucion

def mostrar_ranking_pygame() -> bool:
    """Muestra el ranking en Pygame
    Retorna: Un booleano"""
    
    recursos = cargar_recursos_puntajes()
    pantalla = recursos["pantalla"]
    fondo_puntaje = recursos["fondo_puntaje"]
    fuente_titulo = recursos["fuente_titulo"]
    fuente_lista = recursos["fuente_lista"]
    
    nombres_ventanas("Nonograma - Ranking")
    
    ranking = obtener_ranking()
    
    mostrando = True
    while mostrando:
        mostrar_imagen(pantalla, fondo_puntaje, posicion=(0, 0), escala=None)
        
        escribir_texto(pantalla, "RANKING - TOP 10", fuente_titulo, 
                      (368, 40), centrado=True, color=COLORES["blanco"])
        
        if not ranking:
            escribir_texto(pantalla, "No hay registros aún", fuente_lista, 
                          (368, 200), centrado=True, color=COLORES["blanco"])
        else:
            escribir_texto(pantalla, "Pos", fuente_titulo, (80, 85), color=COLORES["negro"])
            escribir_texto(pantalla, "Jugador", fuente_titulo, (200, 85), color=COLORES["negro"])  
            escribir_texto(pantalla, "Nonograma", fuente_titulo, (380, 85), color=COLORES["negro"])  
            escribir_texto(pantalla, "Tiempo", fuente_titulo, (550, 85), color=COLORES["negro"])  
            
            for i, registro in enumerate(ranking):
                y_pos = 130 + i * 30 
                
                escribir_texto(pantalla, f"{i+1}°", fuente_lista, (80, y_pos), color=COLORES["negro"])
                escribir_texto(pantalla, registro['Jugador'][:10], fuente_lista, (200, y_pos), color=COLORES["negro"])
                escribir_texto(pantalla, registro['Nonograma'][:12], fuente_lista, (380, y_pos), color=COLORES["negro"])
                escribir_texto(pantalla, registro['Tiempo Formateado'], fuente_lista, (550, y_pos), color=COLORES["negro"])
        
        escribir_texto(pantalla, "Presiona ESC para volver al menú", fuente_lista, 
                      (368, 465), centrado=True, color=COLORES["negro"])
        
        pygame.display.flip()

        eventos = pygame.event.get()
        mostrando = manejar_eventos_salida(mostrando, eventos, teclas_cerrar=[pygame.QUIT])
        
        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    mostrando = False
    
    return mostrando
                    
def mostrar_mensaje_error(mensaje: str) -> bool:
    """Muestra un mensaje de error temporal
    Retorna: un booleano"""
    pantalla = crear_pantalla(600, 400)
    fuente = cargar_fuente(tamaño=30)
    
    nombres_ventanas("Error")
    
    mostrando = True
    while mostrando:
        pantalla.fill((255, 200, 200))
        
        escribir_texto(pantalla, "ERROR", fuente, (300, 100), centrado=True, color=(255, 0, 0))
        escribir_texto(pantalla, mensaje, fuente, (300, 180), centrado=True)
        escribir_texto(pantalla, "Presiona cualquier tecla para continuar", 
                      cargar_fuente(tamaño=20), (300, 280), centrado=True)
        
        pygame.display.flip()
        
        eventos = pygame.event.get()
        mostrando = manejar_eventos_salida(mostrando, eventos, teclas_cerrar=[pygame.QUIT])

        for evento in eventos:
            if evento.type == pygame.KEYDOWN:
                mostrando = False
    
    return mostrando
    