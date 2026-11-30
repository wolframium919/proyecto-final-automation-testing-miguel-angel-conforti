import logging


def obtener_logger(nombre):
    """Devuelve un logger; pytest lo escribe en reports/ejecucion.log."""
    return logging.getLogger(nombre)
