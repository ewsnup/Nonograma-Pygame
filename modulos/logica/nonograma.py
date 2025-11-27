"""
Módulo que contiene los nonogramas en formato de matrices separadas
"""

from .funciones_nonograma import obtener_pistas_filas, obtener_pistas_columnas

SOLUCION_CARAMELO = [
    [1, 1, 0, 1, 1, 1, 1, 1],
    [1, 0, 0, 1, 1, 1, 1, 1],
    [0, 0, 1, 0, 0, 1, 1, 1],
    [1, 1, 0, 0, 0, 0, 1, 1],
    [1, 1, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 0, 0, 1, 0, 0],
    [1, 1, 1, 1, 1, 0, 0, 1],
    [1, 1, 1, 1, 1, 0, 1, 1]
]

SOLUCION_ENCHUFE = [
    [0, 0, 1, 1, 1, 0, 0, 0],
    [1, 1, 1, 0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0, 1, 1, 1],
    [1, 1, 1, 0, 0, 1, 0, 1],
    [0, 0, 1, 1, 1, 0, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 1],
    [0, 1, 1, 1, 1, 0, 0, 1],
    [1, 1, 0, 0, 1, 1, 1, 1]
]

SOLUCION_MORDIDA = [
    [1, 1, 1, 1, 1, 0, 0, 0],
    [1, 0, 1, 0, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 0, 1, 0, 0, 0, 1],
    [1, 1, 0, 0, 0, 0, 0, 0],
    [1, 1, 0, 0, 0, 1, 0, 0],
    [1, 1, 1, 1, 1, 1, 1, 1],
    [0, 1, 1, 1, 0, 0, 0, 0]
]

SOLUCION_PESCADO = [
    [1, 1, 1, 1, 0, 0, 0, 0],
    [1, 0, 1, 0, 1, 1, 1, 1],
    [1, 1, 1, 0, 1, 1, 1, 0],
    [1, 0, 0, 1, 1, 1, 0, 0],
    [0, 1, 1, 1, 1, 1, 0, 0],
    [1, 0, 1, 1, 1, 1, 1, 1],
    [0, 0, 0, 0, 0, 1, 1, 0],
    [0, 0, 0, 0, 0, 1, 0, 0]
]

nonogramas = [
    {
        "nombre": "Caramelo",
        "filas": 8,
        "columnas": 8,
        "pistas_filas": obtener_pistas_filas(SOLUCION_CARAMELO),
        "pistas_columnas": obtener_pistas_columnas(SOLUCION_CARAMELO),
        "solucion": SOLUCION_CARAMELO
    },
    {
        "nombre": "Enchufe",
        "filas": 8,
        "columnas": 8,
        "pistas_filas": obtener_pistas_filas(SOLUCION_ENCHUFE),
        "pistas_columnas": obtener_pistas_columnas(SOLUCION_ENCHUFE),
        "solucion": SOLUCION_ENCHUFE
    },
    {
        "nombre": "Mordida",
        "filas": 8,
        "columnas": 8,
        "pistas_filas": obtener_pistas_filas(SOLUCION_MORDIDA),
        "pistas_columnas": obtener_pistas_columnas(SOLUCION_MORDIDA),
        "solucion": SOLUCION_MORDIDA
    },
    {
        "nombre": "Pescado",
        "filas": 8,
        "columnas": 8,
        "pistas_filas": obtener_pistas_filas(SOLUCION_PESCADO),
        "pistas_columnas": obtener_pistas_columnas(SOLUCION_PESCADO),
        "solucion": SOLUCION_PESCADO
    }
]