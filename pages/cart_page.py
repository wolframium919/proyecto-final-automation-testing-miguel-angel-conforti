from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    ITEMS = (By.CLASS_NAME, "cart_item")
    NOMBRES = (By.CLASS_NAME, "inventory_item_name")
    PRECIOS = (By.CLASS_NAME, "inventory_item_price")
    BOTON_REMOVER = (By.CSS_SELECTOR, ".cart_item button")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def esta_cargada(self):
        self.esperar_url("cart.html")

    def cantidad_items(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def nombre_item(self):
        return self.obtener_texto(self.NOMBRES)

    def precio_item(self):
        return self.obtener_texto(self.PRECIOS)

    def remover_item(self):
        self.log.info("Removiendo item del carrito")
        self.click(self.BOTON_REMOVER)

    def ir_a_checkout(self):
        self.click(self.BOTON_CHECKOUT)
