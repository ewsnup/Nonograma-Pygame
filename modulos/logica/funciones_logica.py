import random
import os

from modulos.jugador.funciones_jugador import guardar_completado
from modulos.interfaz.recursos import *
from modulos.logica.funciones_nonograma import verificar_celda_correcta, verificar_solucion_completa

def formatear_tiempo(segundos) -> str:
    """
    Convierte segundos a formato mm:ss
    Parametros:
    segundos: Tiempo en segundos
    Retorna:
    str: Tiempo formateado como mm:ss
    """
    minutos = int(segundos // 60)
    segundos = int(segundos % 60)
    return f"{minutos:02d}:{segundos:02d}"

def manejar_eventos_salida(ejecucion, eventos, teclas_cerrar=None) -> bool:
    """
    Maneja los eventos de salida de pygame
    Parametros:
    ejecucion: Estado actual de ejecución
    eventos: Lista de eventos de pygame
    teclas_cerrar: Lista de teclas que cierran la aplicación
    Retorna:
    bool: Nuevo estado de ejecución
    """
    for evento in eventos:
        if evento.type == pygame.QUIT:
            ejecucion = False
        if evento.type == pygame.KEYDOWN and teclas_cerrar:
            if evento.key in teclas_cerrar:
                ejecucion = False
    return ejecucion

def solicitar_nombre_jugador(pantalla, recursos) -> str:
    """
    Solicita el nombre del jugador mediante interfaz gráfica
    Parametros:
    pantalla: Superficie de pygame donde dibujar
    recursos: Diccionario con recursos cargados    
    Retorna:        
    str: Nombre del jugador o string vacío si se cancela
    """
    nombre = ""
    ingresando = True
    fuente_titulo = recursos["fuente_titulo"]
    fuente_normal = recursos["fuente_normal"]
    
    while ingresando:
        pantalla.fill(COLORES["pedir_nombre"])
        
        escribir_texto(pantalla, "INGRESA TU NOMBRE:", fuente_titulo, 
                      (368, 150), centrado=True, color=COLORES["nombre"], sombra=True)
        
        campo_rect = pygame.Rect(218, 200, 300, 50)
        dibujar_rect(pantalla, COLORES["fondo"], campo_rect, border_radius=8)
        dibujar_rect(pantalla, COLORES["nombre"], campo_rect, 3, border_radius=8)
        
        if nombre:
            escribir_texto(pantalla, nombre, fuente_normal, 
                          (368, 225), centrado=True, color=COLORES["blanco"])
        else:
            escribir_texto(pantalla, "_", fuente_normal, 
                          (368, 225), centrado=True, color=COLORES["blanco"])
        
        escribir_texto(pantalla, "Presiona ENTER para continuar", fuente_normal, 
                      (368, 280), centrado=True, color=COLORES["blanco"])
        escribir_texto(pantalla, "(Máximo 12 caracteres)", cargar_fuente(tamaño=16), 
                      (368, 310), centrado=True, color=COLORES["blanco"])
        
        pygame.display.flip()
        
        eventos = pygame.event.get()
        
        for evento in eventos:
            if evento.type == pygame.QUIT:
                ingresando = False
                return ""
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN and nombre:
                    ingresando = False
                elif evento.key == pygame.K_BACKSPACE:
                    nombre = nombre[:-1]
                elif evento.key == pygame.K_ESCAPE:
                    ingresando = False
                    return ""
                elif len(nombre) < 12 and evento.unicode.isprintable():
                    nombre += evento.unicode
    
    return nombre

def mostrar_instrucciones_juego(pantalla, nombre) -> bool:
    """
    Muestra las instrucciones del juego
    Parametros:
    pantalla: Superficie de pygame donde dibujar
    nombre: Nombre del jugador
    Retorna:
    Un booleano
    """
    mostrando = True
    recursos_instrucciones = cargar_recursos_instrucciones()
    fondo_instrucciones = recursos_instrucciones["fondo_instrucciones"]
    fuente_titulo = recursos_instrucciones["fuente_titulo"]
    fuente_subtitulo = recursos_instrucciones["fuente_subtitulo"]
    fuente_texto = recursos_instrucciones["fuente_texto"]
    
    while mostrando:
        mostrar_imagen(pantalla, fondo_instrucciones, posicion=(0, 0), escala=None)
        
        escribir_texto(pantalla, f"¡BIENVENIDO {nombre.upper()}!", fuente_titulo, 
                      (368, 60), centrado=True, color=COLORES["blanco"], sombra=True)
        
        escribir_texto(pantalla, "CÓMO JUGAR", fuente_subtitulo, 
                      (368, 110), centrado=True, color=COLORES["blanco"])
        
        instrucciones = [
            " > OBJETIVO: Descubrir la imagen oculta",
            " > PISTAS: Los números indican grupos de celdas consecutivas",
            " > CONTROLES:",
            "   • Clic izquierdo: Pintar celda",
            "   • Clic derecho: Marcar con X",
            "   • Clic derecho sobre la X: Borra la X",
            "   • Entre grupos debe haber al menos 1 celda vacía",
            " > Tienes 3 vidas - ¡Cada error cuenta!",
            " > Completa el nonograma lo más rápido posible"
        ]
        
        for i, linea in enumerate(instrucciones):
            color = COLORES["hambur"] if not linea.startswith("   •") else COLORES["hambur"]
            fuente = fuente_subtitulo if linea.startswith((" >")) else fuente_texto
            
            escribir_texto(pantalla, linea, fuente, (80, 124 + i * 35), color=color)
        
        escribir_texto(pantalla, "Presiona cualquier tecla para continuar", fuente_subtitulo, 
                      (368, 470), centrado=True, color=COLORES["negro"])
        
        pygame.display.flip()
        
        eventos = pygame.event.get()

        for evento in eventos:
            if evento.type == pygame.QUIT:
                mostrando = False
            elif evento.type == pygame.KEYDOWN:
                mostrando = False

    return mostrando

def seleccionar_nonograma_aleatorio(nonogramas: list) -> dict | None:
    """
    Selecciona un nonograma aleatorio de la lista
    Parametros:
    nonogramas: Lista de nonogramas disponibles
    Retorna:
    dict | None: Nonograma seleccionado o None si no hay disponibles
    """
    if nonogramas and len(nonogramas) > 0: 
        return random.choice(nonogramas)
    else:
        return None

def procesar_errores_tiempo_real(errores: dict, tiempo_actual: int, vidas: int) -> tuple:
    """
    Verifica los errores y aplica penalizaciones después de 3 segundos
    Parametros:
    errores: Diccionario con posiciones y tiempos de error
    tiempo_actual: Tiempo actual en milisegundos
    vidas: Número de vidas actuales
    Retorna:
    tupla: (nuevas_vidas, penalizacion_activa)
    """
    penalizacion_activa = False
    errores_a_eliminar = []
    
    for posicion, tiempo_error in errores.items():
        tiempo_transcurrido = (tiempo_actual - tiempo_error) // 1000
        
        if tiempo_transcurrido >= 3:
            vidas -= 1
            errores_a_eliminar.append(posicion)
            penalizacion_activa = True
    
    for posicion in errores_a_eliminar:
        del errores[posicion]
    
    return vidas, penalizacion_activa

def procesar_clic_celda(evento, grid, nonograma, pantalla, errores, tiempo_actual):
    """
    Procesa los clics del mouse en el grid del nonograma
    Parametros:
        evento: Evento de pygame del clic
        grid: Matriz del estado actual del juego
        nonograma: Diccionario con información del nonograma
        pantalla: Superficie de pygame
        errores: Diccionario de errores actuales
        tiempo_actual: Tiempo actual en milisegundos
    """
    celda_size = 35 
    filas = len(grid)
    columnas = len(grid[0])
    
    ANCHO_PANTALLA, ALTO_PANTALLA = pantalla.get_size()
    
    ancho_total_grid = columnas * celda_size
    alto_total_grid = filas * celda_size
    margen_x = (ANCHO_PANTALLA - ancho_total_grid) // 2
    margen_y = (ALTO_PANTALLA - alto_total_grid) // 2 + 30
    
    x, y = evento.pos
    
    if (margen_x <= x < margen_x + ancho_total_grid and 
        margen_y <= y < margen_y + alto_total_grid):
        
        columna = (x - margen_x) // celda_size
        fila = (y - margen_y) // celda_size
        
        if 0 <= fila < filas and 0 <= columna < columnas:
            estado_anterior = grid[fila][columna]
            
            if evento.button == 1: 
                if estado_anterior == 1:
                    grid[fila][columna] = -1
                    if (fila, columna) in errores:
                        del errores[(fila, columna)]
                else:
                    grid[fila][columna] = 1
                    
                    if not verificar_celda_correcta(fila, columna, nonograma['solucion'], grid):
                        errores[(fila, columna)] = tiempo_actual
            
            elif evento.button == 3:
                    if estado_anterior == 0:
                        grid[fila][columna] = -1
                        if (fila, columna) in errores:
                            del errores[(fila, columna)]
                    else:
                        grid[fila][columna] = 0
                        
                        if not verificar_celda_correcta(fila, columna, nonograma['solucion'], grid):
                            errores[(fila, columna)] = tiempo_actual

def dibujar_interfaz_juego(pantalla, grid, nonograma, recursos, nombre_jugador, vidas, tiempo_transcurrido, errores, tiempo_actual):
    """
    Dibuja la interfaz completa del juego de nonograma
    Parametros:
        pantalla: Superficie de pygame donde dibujar
        grid: Matriz del estado actual del juego
        nonograma: Diccionario con información del nonograma
        recursos: Recursos cargados para la interfaz
        nombre_jugador: Nombre del jugador actual
        vidas: Número de vidas restantes
        tiempo_transcurrido: Tiempo transcurrido en segundos
        errores: Diccionario con errores actuales
        tiempo_actual: Tiempo actual en milisegundos
    """
    ANCHO_PANTALLA, ALTO_PANTALLA = pantalla.get_size()
    
    celda_size = 35
    filas = len(grid)
    columnas = len(grid[0])
    
    ancho_total_grid = columnas * celda_size
    alto_total_grid = filas * celda_size
    margen_x = (ANCHO_PANTALLA - ancho_total_grid) // 2
    margen_y = (ALTO_PANTALLA - alto_total_grid) // 2 + 30
    
    fondo = recursos["fondo_tablero"]
    mostrar_imagen(pantalla, fondo, posicion=(0, 0), escala=None)
    
    fuente_titulo = cargar_fuente(tamaño=28, negrita=True)
    fuente_info = cargar_fuente(tamaño=20, negrita=True)
    
    color_vidas = (255, 0, 0) if vidas == 1 else (255, 165, 0) if vidas == 2 else (0, 128, 0)
    
    escribir_texto(pantalla, f"Nonograma: {nonograma['nombre']}", fuente_titulo, 
                  (ANCHO_PANTALLA//2, 20), centrado=True)
    
    escribir_texto(pantalla, f"Jugador: {nombre_jugador} | Vidas: {vidas} | Tiempo: {formatear_tiempo(tiempo_transcurrido)}", 
                  fuente_info, (ANCHO_PANTALLA//2, 50), centrado=True, color=color_vidas)
    
    if errores:
        tiempo_restante = 3 - ((tiempo_actual - min(errores.values())) // 1000)
        escribir_texto(pantalla, f"¡CORRIGE ERRORES! Tiempo: {tiempo_restante}s", 
                      cargar_fuente(tamaño=16, negrita=True), 
                      (ANCHO_PANTALLA//2, 80), centrado=True, color=(255, 0, 0))
    
    fuente_pistas = cargar_fuente(tamaño=20, negrita=True)
    for j, pista_columna in enumerate(nonograma['pistas_columnas']):
        x_columna = margen_x + j * celda_size + celda_size // 2
        
        for k, numero in enumerate(pista_columna):
            if numero != 0:
                y_pista = margen_y - 25 - (k * 20)
                escribir_texto(pantalla, str(numero), fuente_pistas, 
                              (x_columna, y_pista), centrado=True, 
                              color=(255, 255, 255)) 
    
    for i, pista_fila in enumerate(nonograma['pistas_filas']):
        y_fila = margen_y + i * celda_size + celda_size // 2
        
        pista_texto = " ".join(str(num) for num in pista_fila if num != 0)
        if pista_texto:
            escribir_texto(pantalla, pista_texto, fuente_pistas, 
                          (margen_x - 50, y_fila), centrado=True,
                          color=(255, 255, 255))
    
    dibujar_grid_nonograma(pantalla, grid, celda_size, margen_x, margen_y, errores, tiempo_actual)
    
    fuente_instrucciones = cargar_fuente(tamaño=16, negrita=True)
    escribir_texto(pantalla, "Clic Izq: Pintar/Vaciar | Clic Der: Cruz/Eliminar | S: Verificar | R: Reiniciar | ESC: Salir", 
                  fuente_instrucciones, (ANCHO_PANTALLA//2, ALTO_PANTALLA - 20), centrado=True,
                  color=(0, 0, 0))
    
def dibujar_grid_nonograma(pantalla, grid, celda_size, margen_x, margen_y, errores=None, tiempo_actual=None):
    """
    Dibuja el grid del nonograma en la pantalla
    Parametros:
        pantalla: Superficie de pygame donde dibujar
        grid: Matriz del estado actual del juego
        celda_size: Tamaño de cada celda en píxeles
        margen_x: Margen horizontal del grid
        margen_y: Margen vertical del grid
        errores: Diccionario con errores actuales
        tiempo_actual: Tiempo actual en milisegundos
    """
    if errores is None:
        errores = {}
    
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            x = margen_x + j * celda_size
            y = margen_y + i * celda_size
            
            rect = pygame.Rect(x, y, celda_size, celda_size)
            
            if (i, j) in errores:
                tiempo_error = errores[(i, j)]
                tiempo_transcurrido = (tiempo_actual - tiempo_error) // 1000
                
                if tiempo_transcurrido >= 2:
                    color_fondo = (255, 200, 200)
                else:
                    color_fondo = (255, 255, 200)
                
                pygame.draw.rect(pantalla, color_fondo, rect)
            else:
                pygame.draw.rect(pantalla, (255, 255, 255), rect)
            
            pygame.draw.rect(pantalla, (0, 0, 0), rect, 2)
            
            if grid[i][j] == 1:
                pygame.draw.rect(pantalla, (0, 0, 0), rect.inflate(-6, -6))
            elif grid[i][j] == 0:
                pygame.draw.line(pantalla, (255, 0, 0), 
                               (x + 5, y + 5), (x + celda_size - 5, y + celda_size - 5), 3)
                pygame.draw.line(pantalla, (255, 0, 0),
                               (x + celda_size - 5, y + 5), (x + 5, y + celda_size - 5), 3)

def mostrar_pantalla_victoria(nombre_jugador, tiempo_transcurrido, nombre_nonograma) -> bool:
    """
    Muestra la pantalla de victoria cuando se completa un nonograma
    Parametros:
        nombre_jugador: Nombre del jugador
        tiempo_transcurrido: Tiempo total en segundos
        nombre_nonograma: Nombre del nonograma completado
    Retorna: Booleano
    """
    ANCHO = 800
    ALTO = 532
    pantalla = crear_pantalla(ANCHO, ALTO)
    nombres_ventanas("¡Victoria!")
    
    imagen_original = pygame.image.load(os.path.join(RUTA_BASE, "..", "..", "..", "imagenes", "ganador.jpg"))
    imagen_victoria = pygame.transform.scale(imagen_original, (ANCHO, ALTO))

    sonido_victoria_path = os.path.join(RUTA_BASE, "..", "..", "..", "sonido", "ganador.mp3")
    if os.path.exists(sonido_victoria_path):
        reproducir_sonido(sonido_victoria_path)

    fuente_titulo = cargar_fuente(tamaño=48, negrita=True)
    fuente_subtitulo = cargar_fuente(tamaño=28, negrita=True)
    fuente_info = cargar_fuente(tamaño=22, negrita=False)
    fuente_continuar = cargar_fuente(tamaño=18, negrita=False)
    
    mostrando = True
    while mostrando:
        pantalla.blit(imagen_victoria, (0, 0))
        
        overlay = pygame.Surface((ANCHO, 220))
        overlay.set_alpha(80) 
        overlay.fill((255, 255, 255))  
        pantalla.blit(overlay, (0, ALTO//2 - 100))
        
        escribir_texto(pantalla, "¡FELICIDADES!", fuente_titulo, 
                      (ANCHO//2, ALTO//2 - 60), centrado=True, color=(194, 152, 27))
        
        escribir_texto(pantalla, "Nonograma Completado", fuente_subtitulo, 
                      (ANCHO//2, ALTO//2 - 10), centrado=True, color=(0,0,0))
        
        escribir_texto(pantalla, f"Jugador: {nombre_jugador}", fuente_info, 
                      (ANCHO//2, ALTO//2 + 30), centrado=True, color=(0, 0, 0))
        
        escribir_texto(pantalla, f"Tiempo: {formatear_tiempo(tiempo_transcurrido)}", fuente_info, 
                      (ANCHO//2, ALTO//2 + 60), centrado=True, color=(0, 0, 0))
        
        escribir_texto(pantalla, f"Nonograma: {nombre_nonograma}", fuente_info, 
                      (ANCHO//2, ALTO//2 + 90), centrado=True, color=(0, 0, 0))
        
        escribir_texto(pantalla, "Presiona esc para continuar", fuente_continuar, 
                      (ANCHO//2, ALTO - 30), centrado=True, color=(255, 255, 255))
        
        pygame.display.flip()
        
        eventos = pygame.event.get()
        mostrando = manejar_eventos_salida(mostrando, eventos, teclas_cerrar=[pygame.QUIT])

        for evento in eventos:
            if evento.type == pygame.K_ESCAPE:
                mostrando = False
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                mostrando = False

    return mostrando
    
def mostrar_pantalla_game_over(pantalla, nombre_jugador, tiempo_transcurrido) -> bool:
    """
    Muestra la pantalla de Game Over cuando se pierden todas las vidas
    Parametros:
    pantalla: Superficie de pygame
    nombre_jugador: Nombre del jugador
    tiempo_transcurrido: Tiempo total en segundos
    Retorna:
    Booleano
    """
    ANCHO = 735
    ALTO = 565
    pantalla = crear_pantalla(ANCHO, ALTO)
    nombres_ventanas("Game Over")

    imagen_original = pygame.image.load(os.path.join(RUTA_BASE, "..", "..", "..", "imagenes", "perdedor.jpeg"))
    imagen_game_over = pygame.transform.scale(imagen_original, (ANCHO, ALTO))

    sonido_game_over_path = os.path.join(RUTA_BASE, "..", "..", "..", "sonido", "perdedor.mp3")
    if os.path.exists(sonido_game_over_path):
        reproducir_sonido(sonido_game_over_path)

    fuente_titulo = cargar_fuente(tamaño=48, negrita=True)
    fuente_subtitulo = cargar_fuente(tamaño=28, negrita=True)
    fuente_info = cargar_fuente(tamaño=22, negrita=False)
    fuente_continuar = cargar_fuente(tamaño=18, negrita=False)
    
    mostrando = True
    while mostrando:
        pantalla.blit(imagen_game_over, (0, 0))
        
        overlay = pygame.Surface((ANCHO, 220))
        overlay.set_alpha(180) 
        overlay.fill((255, 255, 255))  
        pantalla.blit(overlay, (0, ALTO//2 - 110))
        
        escribir_texto(pantalla, "GAME OVER", fuente_titulo, 
                      (ANCHO//2, ALTO//2 - 70), centrado=True, color=(255, 0, 0))
        
        escribir_texto(pantalla, "Se te acabaron las vidas", fuente_subtitulo, 
                      (ANCHO//2, ALTO//2 - 20), centrado=True, color=(0, 0, 0))
        
        escribir_texto(pantalla, f"Jugador: {nombre_jugador}", fuente_info, 
                      (ANCHO//2, ALTO//2 + 20), centrado=True, color=(0, 0, 0))
        
        escribir_texto(pantalla, f"Tiempo: {formatear_tiempo(tiempo_transcurrido)}", fuente_info, 
                      (ANCHO//2, ALTO//2 + 50), centrado=True, color=(0, 0, 0))
        
        escribir_texto(pantalla, "¡Inténtalo de nuevo!", fuente_info, 
                      (ANCHO//2, ALTO//2 + 80), centrado=True, color=(0, 0, 0))
        
        escribir_texto(pantalla, "Presiona cualquier tecla para continuar", fuente_continuar, 
                      (ANCHO//2, ALTO - 30), centrado=True, color=(255, 255, 255))
        
        pygame.display.flip()
        
        eventos = pygame.event.get()
        mostrando = manejar_eventos_salida(mostrando, eventos, teclas_cerrar=[pygame.QUIT])

        for evento in eventos:
            if evento.type == pygame.K_ESCAPE:
                mostrando = False
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                mostrando = False

    return mostrando
    
def verificar_y_guardar_solucion(grid, nonograma, nombre_jugador, tiempo_transcurrido) -> bool:
    """
    Verifica si el nonograma está completo y correcto, y guarda el resultado
    Parametros:
        grid: Matriz del estado actual del juego
        nonograma: Diccionario con información del nonograma
        nombre_jugador: Nombre del jugador
        tiempo_transcurrido: Tiempo total en segundos
    Retorna:
        bool: True si la solución es correcta, False en caso contrario
    """
    solucion_correcta = verificar_solucion_completa(grid, nonograma['solucion'])
    
    if solucion_correcta:
        print(f"¡FELICIDADES {nombre_jugador}! Nonograma completado correctamente")
        print(f"Tiempo: {formatear_tiempo(tiempo_transcurrido)}")
        
        guardar_completado(nombre_jugador, tiempo_transcurrido, nonograma['nombre'])
        mostrar_pantalla_victoria(nombre_jugador, tiempo_transcurrido, nonograma['nombre'])
    
    return solucion_correcta