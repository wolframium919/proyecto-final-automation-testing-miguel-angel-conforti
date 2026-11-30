from selenium.common.exceptions import (
    ElementClickInterceptedException,
    ElementNotInteractableException,
    NoSuchElementException,
    StaleElementReferenceException,
    WebDriverException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.logger import obtener_logger

# Errores transitorios: la pagina se esta re-renderizando, se reintenta
ERRORES_TRANSITORIOS = (
    NoSuchElementException,
    StaleElementReferenceException,
    ElementClickInterceptedException,
    ElementNotInteractableException,
)


class BasePage:
    """Acciones comunes a todas las páginas."""

    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, 10, ignored_exceptions=ERRORES_TRANSITORIOS)
        self.log = obtener_logger(self.__class__.__name__)

    def esperar_visible(self, locator):
        return self.espera.until(EC.visibility_of_element_located(locator))

    def esperar_url(self, fragmento):
        self.espera.until(EC.url_contains(fragmento))

    def click(self, locator):
        def _click(driver):
            driver.find_element(*locator).click()
            return True

        self.espera.until(_click)

    def click_hasta(self, locator, condicion):
        """Hace clic y reintenta hasta que se cumpla la condicion.

        Evita fallos intermitentes cuando la pagina recien cargo y el clic se pierde.
        """
        def _intentar(driver):
            if condicion(driver):
                return True
            try:
                driver.find_element(*locator).click()
            except WebDriverException:
                pass
            return False

        self.espera.until(_intentar)

    def escribir(self, locator, texto):
        def _escribir(driver):
            elemento = driver.find_element(*locator)
            elemento.clear()
            elemento.send_keys(texto)
            return True

        self.espera.until(_escribir)

    def obtener_texto(self, locator):
        def _leer(driver):
            elemento = driver.find_element(*locator)
            if elemento.is_displayed():
                return (elemento.text,)
            return False

        return self.espera.until(_leer)[0]
