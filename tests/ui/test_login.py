# Pruebas de login. Un solo test que se ejecuta una vez por cada fila de
# data/login_data.csv (parametrización con datos externos).
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.lector_datos import leer_csv

DATOS_LOGIN = leer_csv("login_data.csv")

# El CSV guarda un resultado esperado corto (columna 'resultado'); acá lo traduzco
# al texto que muestra el sitio, que viene en inglés. Así el CSV queda más simple.
MENSAJES_ERROR = {
    "bloqueado": "locked out",
    "credenciales_invalidas": "do not match",
    "usuario_requerido": "Username is required",
    "clave_requerida": "Password is required",
}


# ids: usa la columna 'caso' como nombre de cada ejecución en el reporte
@pytest.mark.parametrize("datos", DATOS_LOGIN, ids=[d["caso"] for d in DATOS_LOGIN])
def test_login_parametrizado(driver, datos):
    """Login con datos del CSV: casos exitosos y escenarios negativos."""
    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion(datos["usuario"], datos["contrasena"])

    if datos["resultado"] == "exitoso":
        # Caso positivo: debe llegar a la página de productos
        assert InventoryPage(driver).esta_cargada()
    else:
        # Caso negativo: debe aparecer el mensaje de error que corresponde
        assert MENSAJES_ERROR[datos["resultado"]] in login.obtener_error()
