# Operaciones compartidas para interactuar con los elementos de cada página.
# Las esperas explícitas sincronizan las acciones con la carga de la interfaz.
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

# Excepciones transitorias que pueden producirse mientras se actualiza el DOM.
# WebDriverWait vuelve a intentar la condición cuando ocurre alguna de ellas.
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
        # Espera compartida para las interacciones de esta página.
        self.espera = WebDriverWait(driver, 10, ignored_exceptions=ERRORES_TRANSITORIOS)
        # Identificar los registros con el nombre del Page Object.
        self.log = obtener_logger(self.__class__.__name__)

    def esperar_visible(self, locator):
        """Espera a que el elemento esté visible y lo devuelve."""
        return self.espera.until(EC.visibility_of_element_located(locator))

    def esperar_url(self, fragmento):
        """Espera a que la URL actual contenga el texto indicado."""
        self.espera.until(EC.url_contains(fragmento))

    def click(self, locator):
        """Hace clic en el elemento, reintentando si la página todavía cambia."""
        def _click(driver):
            driver.find_element(*locator).click()
            return True

        self.espera.until(_click)

    def click_hasta(self, locator, condicion):
        """Hace clic y reintenta hasta que se cumpla la condición.

        Lo agregué porque a veces el clic se perdía si la página recién había
        cargado. Primero chequea la condición; si no se cumple, vuelve a hacer clic.
        """
        def _intentar(driver):
            if condicion(driver):
                return True
            try:
                driver.find_element(*locator).click()
            except WebDriverException:
                pass  # El siguiente ciclo de espera realizará un nuevo intento.
            return False

        self.espera.until(_intentar)

    def escribir(self, locator, texto):
        """Borra el campo y escribe el texto."""
        def _escribir(driver):
            elemento = driver.find_element(*locator)
            elemento.clear()
            elemento.send_keys(texto)
            return True

        self.espera.until(_escribir)

    def obtener_texto(self, locator):
        """Devuelve el texto de un elemento visible.

        El texto se devuelve dentro de una tupla para que la espera no confunda
        un texto vacío con 'todavía no está listo'.
        """
        def _leer(driver):
            elemento = driver.find_element(*locator)
            if elemento.is_displayed():
                return (elemento.text,)
            return False

        return self.espera.until(_leer)[0]
