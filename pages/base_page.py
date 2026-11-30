# Clase base de todos los Page Objects.
# Junta las acciones comunes (esperar, hacer clic, escribir, leer texto) para
# no repetirlas en cada página. Todas usan esperas explícitas, nunca time.sleep.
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

# Errores que aparecen cuando la página todavía se está dibujando.
# En vez de fallar, la espera los ignora y vuelve a intentar.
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
        # Espera máxima de 10 segundos; reintenta si ocurre un error transitorio
        self.espera = WebDriverWait(driver, 10, ignored_exceptions=ERRORES_TRANSITORIOS)
        # Cada página tiene su logger con el nombre de la clase (LoginPage, CartPage...)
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
                pass  # si falla este intento, se prueba de nuevo en el siguiente ciclo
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
