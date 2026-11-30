# Proyecto Final - Automation Testing

Framework de automatización de pruebas de UI (SauceDemo) y API (JSONPlaceholder).

## Tecnologías
Python, Pytest, Selenium WebDriver, Requests, pytest-html, Git/GitHub.

## Estructura
```
pages/        Page Objects (login, inventario, carrito, checkout)
tests/ui/     Pruebas de UI
tests/api/    Pruebas de API
data/         Datos de prueba (login_data.csv)
utils/        Logger y lector de CSV
reports/      Reporte HTML y log de ejecución
screenshots/  Capturas de pruebas fallidas
conftest.py   Fixtures, capturas automáticas y reporte
```

## Instalación
Requiere Python 3.10+ y Google Chrome.
```bash
python -m pip install -r requirements.txt
```

## Ejecución
```bash
python -m pytest              # todas las pruebas
python -m pytest tests/ui     # solo UI
python -m pytest tests/api    # solo API
```

## Reportes
- `reports/reporte.html`: tests ejecutados, estado, duración y captura de pantalla en los fallidos.
- `reports/ejecucion.log`: log con los pasos clave de la ejecución.
- `screenshots/`: capturas con nombre `fecha_hora_nombre-del-test.png`.
