import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.lector_datos import leer_csv

DATOS_LOGIN = leer_csv("login_data.csv")

# Resultado esperado (columna 'resultado' del CSV) -> texto que muestra el sitio
MENSAJES_ERROR = {
    "bloqueado": "locked out",
    "credenciales_invalidas": "do not match",
    "usuario_requerido": "Username is required",
    "clave_requerida": "Password is required",
}


@pytest.mark.parametrize("datos", DATOS_LOGIN, ids=[d["caso"] for d in DATOS_LOGIN])
def test_login_parametrizado(driver, datos):
    """Login con datos del CSV: casos exitosos y escenarios negativos."""
    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion(datos["usuario"], datos["contrasena"])

    if datos["resultado"] == "exitoso":
        assert InventoryPage(driver).esta_cargada()
    else:
        assert MENSAJES_ERROR[datos["resultado"]] in login.obtener_error()
