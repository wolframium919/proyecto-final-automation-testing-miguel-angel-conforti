from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.logger import obtener_logger


class BasePage:
    """Acciones comunes a todas las páginas."""

    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, 10)
        self.log = obtener_logger(self.__class__.__name__)

    def esperar_visible(self, locator):
        return self.espera.until(EC.visibility_of_element_located(locator))

    def esperar_url(self, fragmento):
        self.espera.until(EC.url_contains(fragmento))

    def click(self, locator):
        self.esperar_visible(locator).click()

    def escribir(self, locator, texto):
        elemento = self.esperar_visible(locator)
        elemento.clear()
        elemento.send_keys(texto)

    def obtener_texto(self, locator):
        return self.esperar_visible(locator).text
