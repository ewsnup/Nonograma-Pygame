"""
Juego Nonograma - Archivo principal
"""
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), 'modulos'))

from modulos.interfaz import ejecutar_aplicacion

if __name__ == "__main__":
    ejecutar_aplicacion()