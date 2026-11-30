# Proyecto Final - Framework de Automatización de Pruebas

Autor: Miguel Angel Conforti

## Propósito

Framework de automatización de pruebas en Python que combina:

- **Pruebas de UI** sobre [SauceDemo](https://www.saucedemo.com/) con Selenium WebDriver y el patrón Page Object Model.
- **Pruebas de API** sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/) con la biblioteca Requests.

Cada ejecución genera un reporte HTML con capturas de pantalla de los tests fallidos y un log con los pasos realizados. Los tests son independientes entre sí: cada test de UI abre su propio navegador, por lo que la falla de uno no afecta a los demás.

## Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3.10+ | Lenguaje principal |
| Pytest | Framework de testing |
| Selenium WebDriver | Automatización de la interfaz web (Chrome) |
| Requests | Pruebas de API |
| pytest-html | Reporte HTML |
| Git y GitHub | Control de versiones |

## Estructura del proyecto

```
.
├── conftest.py              # Fixture del navegador, capturas en fallos y logging de resultados
├── pytest.ini               # Configuración de pytest, reporte HTML y log
├── requirements.txt         # Dependencias
├── data/
│   └── login_data.csv       # Datos de prueba del login (un caso por fila)
├── pages/                   # Page Objects (una clase por página)
│   ├── base_page.py         # Acciones comunes: esperas, clic, escribir, leer texto
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/                  # Pruebas de interfaz (login, inventario, carrito, checkout)
│   └── api/                 # Pruebas de API (GET, POST, DELETE)
├── utils/
│   ├── lector_datos.py      # Lectura de archivos CSV
│   └── logger.py            # Logger usado por las páginas y los tests
├── reports/                 # Reporte HTML y log (se generan al ejecutar)
└── screenshots/             # Capturas de los tests fallidos (se generan al ejecutar)
```

## Tests incluidos (17)

| Tipo | Archivo | Qué verifica |
|---|---|---|
| UI | `test_login.py` | Login con 8 casos desde CSV: 2 exitosos y 6 negativos |
| UI | `test_inventory.py` | Catálogo de productos y ordenamiento por precio |
| UI | `test_cart.py` | Agregar y quitar productos del carrito |
| UI | `test_checkout.py` | Flujo completo de compra |
| API | `test_jsonplaceholder.py` | GET (200 y 404), POST (201) y DELETE (200) |

### Datos de prueba

`data/login_data.csv` tiene una fila por caso. Para agregar uno, sumá una fila sin modificar el código:

```
caso,usuario,contrasena,resultado
usuario_inexistente_pepito,pepito,clave123,credenciales_invalidas
```

Valores posibles de `resultado`: `exitoso`, `bloqueado`, `credenciales_invalidas`, `usuario_requerido` y `clave_requerida`.

## Instalación

Requisitos: Python 3.10 o superior, Google Chrome y Git.

```bash
git clone https://github.com/wolframium919/proyecto-final-automation-testing-miguel-angel-conforti.git
cd proyecto-final-automation-testing-miguel-angel-conforti
python -m pip install -r requirements.txt
```

Opcional, para usar un entorno virtual:

```bash
python -m venv venv
source venv/Scripts/activate     # Git Bash en Windows
venv\Scripts\Activate.ps1        # PowerShell
source venv/bin/activate         # Mac / Linux
```

## Ejecución de las pruebas

```bash
python -m pytest                  # todas las pruebas
python -m pytest tests/ui         # solo UI
python -m pytest tests/api        # solo API
python -m pytest tests/ui/test_login.py   # un archivo
HEADLESS=1 python -m pytest       # Chrome sin ventana (Mac/Linux/Git Bash)
```

Al finalizar, pytest muestra el resumen en la terminal e indica la ruta del reporte generado.

## Cómo interpretar los reportes

Cada ejecución sobrescribe los archivos de `reports/`.

### Reporte HTML (`reports/reporte.html`)

Abrilo con el navegador. Es un único archivo autocontenido.

- **Resumen superior:** cantidad de tests ejecutados y cuántos pasaron, fallaron u otros estados. Las casillas permiten filtrar por resultado.
- **Tabla de resultados:** una fila por test, con el estado (`Passed` o `Failed`), el nombre y la duración.
- **Tests fallidos:** al hacer clic en la fila se despliega el detalle con el error (qué se esperaba y qué se obtuvo), el log del test y la **captura de pantalla** del navegador en el momento de la falla.

### Log (`reports/ejecucion.log`)

Registra los pasos clave en orden, con fecha, nivel, origen y mensaje:

```
2026-11-30 11:52:16 - INFO - LoginPage - Abriendo https://www.saucedemo.com/
2026-11-30 11:52:20 - ERROR - conftest - FAILED: test_checkout_completo
2026-11-30 11:52:21 - INFO - conftest - Captura guardada en: screenshots\...png
```

Para depurar un fallo, buscá la línea `FAILED` y leé las líneas anteriores: muestran qué pasos se ejecutaron antes del error.

### Capturas (`screenshots/`)

Se guardan solo cuando falla un test de UI, con el formato `AAAAMMDD_HHMMSS_nombre_del_test.png`. La misma imagen se incrusta en el reporte HTML.

Los reportes, el log y las capturas se generan en cada ejecución y no se versionan (están en `.gitignore`).

## Problemas frecuentes

- **PowerShell bloquea `Activate.ps1`:** ejecutá `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` en esa ventana y volvé a activar el entorno.
- **Chrome muestra el aviso "Cambia la contraseña":** el fixture `driver` abre Chrome en modo incógnito con el gestor de contraseñas desactivado para evitarlo.
- **Un test de API falla por conexión:** JSONPlaceholder es un servicio público y a veces responde lento. Volvé a ejecutar.
- **`git push` devuelve error 403:** Windows tiene guardadas las credenciales de otra cuenta de GitHub. Borrá la entrada `git:https://github.com` del Administrador de credenciales.
