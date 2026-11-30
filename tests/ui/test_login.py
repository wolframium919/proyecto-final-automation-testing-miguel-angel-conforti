import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.lector_datos import leer_csv

DATOS_LOGIN = leer_csv("login_data.csv")


@pytest.mark.parametrize(
    "datos", DATOS_LOGIN, ids=[f"login_{i}" for i in range(len(DATOS_LOGIN))]
)
def test_login_parametrizado(driver, datos):
    """Login con datos del CSV: caso exitoso y escenarios negativos."""
    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion(datos["usuario"], datos["contrasena"])

    if datos["exito"] == "true":
        assert InventoryPage(driver).esta_cargada()
    else:
        assert datos["mensaje_error"] in login.obtener_error()
