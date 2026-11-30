# Logger utilizado por las páginas y las pruebas.
import logging


def obtener_logger(nombre):
    """Devuelve un logger con el nombre indicado.

    La configuración (formato y archivo) está en pytest.ini y escribe en
    reports/ejecucion.log.
    """
    return logging.getLogger(nombre)
