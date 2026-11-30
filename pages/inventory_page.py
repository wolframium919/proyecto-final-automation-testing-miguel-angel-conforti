from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITULO = (By.CLASS_NAME, "title")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRES = (By.CLASS_NAME, "inventory_item_name")
    PRECIOS = (By.CLASS_NAME, "inventory_item_price")
    BOTON_AGREGAR_PRIMERO = (By.CSS_SELECTOR, ".inventory_item button.btn_inventory")
    CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    ICONO_CARRITO = (By.CLASS_NAME, "shopping_cart_link")
    ORDENAR = (By.CLASS_NAME, "product_sort_container")

    def esta_cargada(self):
        self.esperar_url("inventory.html")
        return self.obtener_texto(self.TITULO) == "Products"

    def cantidad_productos(self):
        self.esperar_visible(self.PRODUCTOS)
        return len(self.driver.find_elements(*self.PRODUCTOS))

    def nombre_primer_producto(self):
        return self.driver.find_elements(*self.NOMBRES)[0].text

    def precio_primer_producto(self):
        return self.driver.find_elements(*self.PRECIOS)[0].text

    def agregar_primer_producto(self):
        self.log.info("Agregando primer producto al carrito")
        self.click(self.BOTON_AGREGAR_PRIMERO)

    def cantidad_en_carrito(self):
        return self.obtener_texto(self.CONTADOR_CARRITO)

    def ordenar_por(self, valor):
        """Valores: az, za, lohi, hilo."""
        from selenium.webdriver.support.ui import Select
        self.log.info("Ordenando productos por '%s'", valor)
        Select(self.esperar_visible(self.ORDENAR)).select_by_value(valor)

    def obtener_precios(self):
        return [float(p.text.replace("$", "")) for p in self.driver.find_elements(*self.PRECIOS)]

    def ir_al_carrito(self):
        self.click(self.ICONO_CARRITO)
