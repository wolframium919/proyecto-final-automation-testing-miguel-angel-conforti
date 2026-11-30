# Pruebas de autenticación con los escenarios definidos en login_data.csv.
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.lector_datos import leer_csv

DATOS_LOGIN = leer_csv("login_data.csv")

# Relacionar los resultados del CSV con los fragmentos de los mensajes del sitio.
MENSAJES_ERROR = {
    "bloqueado": "locked out",
    "credenciales_invalidas": "do not match",
    "usuario_requerido": "Username is required",
    "clave_requerida": "Password is required",
}


# Usar el identificador del caso como nombre en el reporte.
@pytest.mark.parametrize("datos", DATOS_LOGIN, ids=[d["caso"] for d in DATOS_LOGIN])
def test_login_parametrizado(driver, datos):
    """Login con datos del CSV: casos exitosos y escenarios negativos."""
    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion(datos["usuario"], datos["contrasena"])

    if datos["resultado"] == "exitoso":
        # El acceso válido debe abrir el catálogo.
        assert InventoryPage(driver).esta_cargada()
    else:
        # El acceso inválido debe mostrar el mensaje esperado.
        assert MENSAJES_ERROR[datos["resultado"]] in login.obtener_error()
