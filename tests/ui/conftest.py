# Fixtures que usan solo los tests de UI.
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def inventario(driver):
    """Deja al usuario logueado y parado en la página de productos.

    Lo hice como fixture para no repetir el login en cada test que lo necesita
    (carrito, checkout, inventario).
    """
    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion("standard_user", "secret_sauce")

    pagina = InventoryPage(driver)
    # Si el login falló, corto acá con un error claro en vez de seguir
    assert pagina.esta_cargada()
    return pagina
