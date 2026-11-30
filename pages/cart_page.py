# Page Object de la página del carrito.
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    """Carrito de compras de SauceDemo."""

    # Localizadores
    ITEMS = (By.CLASS_NAME, "cart_item")
    NOMBRES = (By.CLASS_NAME, "inventory_item_name")
    PRECIOS = (By.CLASS_NAME, "inventory_item_price")
    BOTON_REMOVER = (By.CSS_SELECTOR, ".cart_item button")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def esta_cargada(self):
        """Espera a que la URL sea la del carrito."""
        self.esperar_url("cart.html")

    def cantidad_items(self):
        """Cuenta los productos que hay en el carrito."""
        return len(self.driver.find_elements(*self.ITEMS))

    def nombre_item(self):
        """Devuelve el nombre del producto que está en el carrito."""
        return self.obtener_texto(self.NOMBRES)

    def precio_item(self):
        """Devuelve el precio del producto que está en el carrito."""
        return self.obtener_texto(self.PRECIOS)

    def remover_item(self):
        """Quita el producto del carrito y espera a que desaparezca de la lista."""
        self.log.info("Removiendo item del carrito")
        # Uso click_hasta para no contar los items antes de que la página se actualice
        self.click_hasta(
            self.BOTON_REMOVER,
            lambda d: len(d.find_elements(*self.ITEMS)) == 0,
        )

    def ir_a_checkout(self):
        """Hace clic en Checkout y espera a que cargue el primer paso del pago."""
        self.click_hasta(
            self.BOTON_CHECKOUT,
            lambda d: "checkout-step-one" in d.current_url,
        )
