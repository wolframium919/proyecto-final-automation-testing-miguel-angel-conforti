import base64
import logging
import os
from datetime import datetime

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

os.makedirs("reports", exist_ok=True)
os.makedirs("screenshots", exist_ok=True)

logger = logging.getLogger("conftest")


@pytest.fixture
def driver():
    """Navegador nuevo por test (los tests son independientes). HEADLESS=1 para CI."""
    opciones = Options()
    if os.getenv("HEADLESS") == "1":
        opciones.add_argument("--headless=new")
        opciones.add_argument("--window-size=1920,1080")
    navegador = webdriver.Chrome(options=opciones)
    navegador.maximize_window()
    yield navegador
    navegador.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when != "call":
        return

    if reporte.passed:
        logger.info("PASSED: %s", item.name)
    elif reporte.failed:
        logger.error("FAILED: %s", item.name)
        navegador = item.funcargs.get("driver")
        if navegador is None and "inventario" in item.funcargs:
            navegador = item.funcargs["inventario"].driver
        if navegador:
            marca = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_seguro = item.name.replace("[", "_").replace("]", "")
            ruta = os.path.join("screenshots", f"{marca}_{nombre_seguro}.png")
            navegador.save_screenshot(ruta)
            logger.info("Captura guardada en: %s", ruta)
            with open(ruta, "rb") as archivo:
                imagen = base64.b64encode(archivo.read()).decode()
            reporte.extras = getattr(reporte, "extras", []) + [extras.image(imagen)]
    elif reporte.skipped:
        logger.warning("SKIPPED: %s", item.name)
