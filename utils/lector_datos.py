# Lectura de datos de prueba desde archivos CSV.
import csv
import os

# Ruta a la carpeta data/, que está al lado de utils/
RUTA_DATA = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def leer_csv(nombre_archivo):
    """Lee un CSV de la carpeta data/ y devuelve una lista de diccionarios.

    Cada fila es un diccionario cuyas claves son los títulos de las columnas.
    """
    ruta = os.path.join(RUTA_DATA, nombre_archivo)
    with open(ruta, newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))
