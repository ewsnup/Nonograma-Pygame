import csv
import os

ARCHIVO_RANKING = os.path.join(os.path.dirname(__file__), "..", "..", "ranking.csv")

def archivo_ranking_existe() -> bool:  
    """Función que verifica la existencia o no del archivo 'ranking.csv'.
    Devuelve un bool que determina si existe o no."""
    
    existe = False
    try:
        with open(ARCHIVO_RANKING, "r", newline="") as archivo:
            existe = bool(archivo.readline())
    except FileNotFoundError:
        existe = False
        
    return existe

def guardar_completado(usuario, tiempo_segundos, nonograma):
    """Función que crea un archivo ranking.csv. Una vez que ya existe, agrega los valores de las variables 'usuario', 'tiempo_segundos' y 'nonograma'.
    Devuelve el archivo ranking.csv, actualizado con cada ejecución del juego."""
    
    nombre_columnas = not archivo_ranking_existe()
    
    tiempo_formateado = f"{tiempo_segundos // 60:02d}:{tiempo_segundos % 60:02d}"

    with open(ARCHIVO_RANKING, "a", newline="") as archivo:
        escritor = csv.writer(archivo, delimiter=',')
        if nombre_columnas:
            escritor.writerow(["Jugador", "Nonograma", "Tiempo (segundos)", "Tiempo Formateado"])
        
        escritor.writerow([usuario, nonograma, tiempo_segundos, tiempo_formateado])

def leer_ranking_csv() -> tuple:
    """Función que lee el archivo 'ranking.csv' y guarda en listas los datos.
    Retorna las listas con los datos del ranking."""
    
    jugadores = []
    nonogramas = []
    tiempos_segundos = []
    tiempos_formateados = []
    
    try:
        with open(ARCHIVO_RANKING, "r", newline="") as archivo:
            lector = csv.reader(archivo, delimiter=',') 
            next(lector)
            
            for fila in lector:
                if len(fila) >= 4:
                    jugadores.append(fila[0])
                    nonogramas.append(fila[1])
                    tiempos_segundos.append(int(fila[2]))
                    tiempos_formateados.append(fila[3])
    except FileNotFoundError:
        print("Archivo ranking.csv no encontrado")

    
    return jugadores, nonogramas, tiempos_segundos, tiempos_formateados

def swap_bubble_sort(listas, i, j):
    """Función que realiza el swap de un bubble sort.
    Devuelve los datos ordenados"""
    for lista in listas:
        aux = lista[i]
        lista[i] = lista[j]
        lista[j] = aux

def bubble_sort_ranking_asc(jugadores, nonogramas, tiempos_segundos, tiempos_formateados):
    """Función que realiza un bubble sort ascendente por tiempo."""

    for i in range(len(tiempos_segundos) - 1):
        for j in range(i + 1, len(tiempos_segundos)):
            if tiempos_segundos[i] > tiempos_segundos[j]:
                swap_bubble_sort([jugadores, nonogramas, tiempos_segundos, tiempos_formateados], i, j)

def obtener_ranking() -> list:
    """Función que obtiene el ranking ordenado por tiempo.
    Retorna una lista de diccionarios con los top 10 registros."""
    
    if not archivo_ranking_existe():
        return []
    
    jugadores, nonogramas, tiempos_segundos, tiempos_formateados = leer_ranking_csv()
    
    if not jugadores:
        return []
    
    bubble_sort_ranking_asc(jugadores, nonogramas, tiempos_segundos, tiempos_formateados)
    
    ranking_top_10 = []
    for i in range(min(10, len(jugadores))):
        registro = {
            'Jugador': jugadores[i],
            'Nonograma': nonogramas[i],
            'Tiempo (segundos)': tiempos_segundos[i],
            'Tiempo Formateado': tiempos_formateados[i]
        }
        ranking_top_10.append(registro)
    
    return ranking_top_10