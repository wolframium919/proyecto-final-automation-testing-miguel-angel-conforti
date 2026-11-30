import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def inventario(driver):
    """Deja al usuario logueado en la página de inventario."""
    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion("standard_user", "secret_sauce")
    pagina = InventoryPage(driver)
    assert pagina.esta_cargada()
    return pagina
