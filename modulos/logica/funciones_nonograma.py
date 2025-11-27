def crear_nonograma_vacio(filas: int, columnas: int) -> list:
    """
    Crea un grid vacío para el nonograma
    Parametros:
    filas: Número de filas del nonograma
    columnas: Número de columnas del nonograma
    Retorna: una lista Matriz representando el grid vacío
    """
    matriz = []

    for _ in range(filas):
        fila = [-1] * columnas
        matriz += [fila]

    return matriz

def obtener_pistas_filas(solucion: list) -> list:
    """
    Calcula las pistas para las filas a partir de la solución
    Parametros: Solucion: Matriz con la solución del nonograma
    Retorna: Una lista de pistas para cada fila
    """
    pistas = []
    for fila in solucion:
        pista_fila = []
        contador = 0
        for celda in fila:
            if celda == 1:
                contador += 1
            elif contador > 0:
                pista_fila.append(contador)
                contador = 0
        if contador > 0:
            pista_fila.append(contador)
        pistas.append(pista_fila)
    return pistas

def obtener_pistas_columnas(solucion: list) -> list:
    """
    Calcula las pistas para las columnas a partir de la solución
    Parametros: Solucion: Matriz con la solución del nonograma
    Retorna: Una lista de pistas para cada columna
    """
    if not solucion:
        return []
    
    pistas = []
    for col in range(len(solucion[0])):
        pista_columna = []
        contador = 0
        for fila in range(len(solucion)):
            if solucion[fila][col] == 1:
                contador += 1
            elif contador > 0:
                pista_columna.append(contador)
                contador = 0
        if contador > 0:
            pista_columna.append(contador)
        pistas.append(pista_columna)
    return pistas

def verificar_celda_correcta(fila: int, columna: int, solucion: list, grid: list) -> bool:
    """
    Verifica si una celda pintada es correcta según la solución
    Parametros:
    fila: Índice de la fila
    columna: Índice de la columna
    solucion: Matriz con la solución
    grid: Matriz con el estado actual del juego    
    Retorna: un booleano, True si la celda es correcta, False en caso contrario
    """
    if not solucion:
        return True
    
    valor_grid = grid[fila][columna]
    valor_solucion = solucion[fila][columna]
    
    if valor_grid == 1:
        return valor_solucion == 1
    
    if valor_grid == 0:
        return valor_solucion == 0
    
    return True

def verificar_solucion_completa(grid: list, solucion: list) -> bool:
    """
    Verifica si el nonograma está completo y correcto
    Parametros:
    grid: Matriz con el estado actual del juego
    solucion: Matriz con la solución del nonograma
    Retorna: un booleano True si la solución es correcta, False en caso contrario
    """
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            valor_grid = grid[i][j]
            valor_solucion = solucion[i][j]
            
            if valor_grid == 1 and valor_solucion == 0:
                return False
            
            if valor_grid != 1 and valor_solucion == 1:
                return False
    
    return True