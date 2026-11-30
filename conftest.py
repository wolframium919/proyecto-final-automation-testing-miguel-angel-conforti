# Configuración global de pytest: navegador y evidencias de ejecución.
import base64
import logging
import os
from datetime import datetime

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Crear los directorios necesarios para los reportes y las capturas.
os.makedirs("reports", exist_ok=True)
os.makedirs("screenshots", exist_ok=True)

logger = logging.getLogger("conftest")


@pytest.fixture
def driver():
    """Abre un Chrome nuevo por cada test y lo cierra al terminar.

    Así cada test es independiente: si uno falla, no arrastra problemas a los demás.
    Con la variable HEADLESS=1 se ejecuta sin ventana (útil para CI).
    """
    opciones = Options()

    # Chrome puede marcar secret_sauce como contraseña comprometida y mostrar una alerta
    # que interfiere con Selenium. Se desactiva el gestor de contraseñas para evitarla.
    opciones.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "safebrowsing.enabled": False,
    })
    opciones.add_experimental_option("excludeSwitches", ["enable-automation"])
    opciones.add_argument("--incognito")
    opciones.add_argument("--disable-save-password-bubble")
    opciones.add_argument("--disable-features=PasswordLeakDetection,PasswordCheck,SafetyCheck")

    if os.getenv("HEADLESS") == "1":
        opciones.add_argument("--headless=new")
        opciones.add_argument("--window-size=1920,1080")

    navegador = webdriver.Chrome(options=opciones)
    navegador.maximize_window()
    yield navegador
    navegador.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook de pytest que se ejecuta después de cada fase de un test.

    Lo uso para dos cosas: dejar en el log si el test pasó o falló, y sacar
    una captura de pantalla cuando falla, que además queda dentro del reporte HTML.
    """
    resultado = yield
    reporte = resultado.get_result()

    # Registrar el resultado una vez finalizada la ejecución del test.
    if reporte.when != "call":
        return

    if reporte.passed:
        logger.info("PASSED: %s", item.name)
    elif reporte.failed:
        logger.error("FAILED: %s", item.name)

        # Recuperar el navegador desde el fixture directo o desde la página de inventario.
        navegador = item.funcargs.get("driver")
        if navegador is None and "inventario" in item.funcargs:
            navegador = item.funcargs["inventario"].driver

        # Las pruebas de API no utilizan navegador y no generan capturas.
        if navegador:
            marca = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_seguro = item.name.replace("[", "_").replace("]", "")
            ruta = os.path.join("screenshots", f"{marca}_{nombre_seguro}.png")
            navegador.save_screenshot(ruta)
            logger.info("Captura guardada en: %s", ruta)

            # Incrustar la captura en el reporte HTML.
            with open(ruta, "rb") as archivo:
                imagen = base64.b64encode(archivo.read()).decode()
            reporte.extras = getattr(reporte, "extras", []) + [extras.image(imagen)]
    elif reporte.skipped:
        logger.warning("SKIPPED: %s", item.name)
