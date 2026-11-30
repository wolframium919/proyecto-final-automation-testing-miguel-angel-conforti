# Page Object del proceso de checkout (datos del comprador y confirmación).
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Pantallas de checkout de SauceDemo."""

    # Localizadores
    NOMBRE = (By.ID, "first-name")
    APELLIDO = (By.ID, "last-name")
    CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    BOTON_FINALIZAR = (By.ID, "finish")
    MENSAJE_EXITO = (By.CLASS_NAME, "complete-header")

    def completar_datos(self, nombre, apellido, codigo_postal):
        """Completa el formulario de datos del comprador y continúa."""
        self.log.info("Completando datos de checkout")
        self.escribir(self.NOMBRE, nombre)
        self.escribir(self.APELLIDO, apellido)
        self.escribir(self.CODIGO_POSTAL, codigo_postal)
        self.click(self.BOTON_CONTINUAR)

    def finalizar_compra(self):
        """Confirma la compra en la pantalla de resumen."""
        self.click(self.BOTON_FINALIZAR)

    def obtener_mensaje_exito(self):
        """Devuelve el mensaje de agradecimiento al terminar la compra."""
        return self.obtener_texto(self.MENSAJE_EXITO)
