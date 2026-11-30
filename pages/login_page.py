from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"
    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_CONTRASENA = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir(self):
        self.log.info("Abriendo %s", self.URL)
        self.driver.get(self.URL)

    def iniciar_sesion(self, usuario, contrasena):
        self.log.info("Login con usuario '%s'", usuario)
        self.escribir(self.CAMPO_USUARIO, usuario)
        self.escribir(self.CAMPO_CONTRASENA, contrasena)
        self.click(self.BOTON_LOGIN)

    def obtener_error(self):
        return self.obtener_texto(self.MENSAJE_ERROR)
