# Pruebas de API contra JSONPlaceholder (https://jsonplaceholder.typicode.com).
# Es una API pública de práctica: simula las operaciones pero no guarda los datos,
# por eso no armé un flujo de "crear y luego consultar".
import pytest
import requests

from utils.logger import obtener_logger

BASE_URL = "https://jsonplaceholder.typicode.com"
# Agrego un User-Agent porque algunos servicios rechazan pedidos sin él
HEADERS = {"User-Agent": "Mozilla/5.0 (automation-tests)"}
# Timeout para que un test no quede colgado si la API no responde
TIMEOUT = 10

log = obtener_logger("api")


def test_get_post_existente():
    """GET: pide un post que existe y valida el código, el id y la estructura del JSON."""
    log.info("GET /posts/1")
    r = requests.get(f"{BASE_URL}/posts/1", headers=HEADERS, timeout=TIMEOUT)
    assert r.status_code == 200
    cuerpo = r.json()
    assert cuerpo["id"] == 1
    # Verifico que estén todas las claves esperadas
    assert {"userId", "id", "title", "body"} <= cuerpo.keys()


def test_get_post_inexistente_devuelve_404():
    """GET (escenario de error): un post que no existe debe devolver 404."""
    log.info("GET /posts/99999")
    r = requests.get(f"{BASE_URL}/posts/99999", headers=HEADERS, timeout=TIMEOUT)
    assert r.status_code == 404


def test_post_crea_recurso():
    """POST: crea un post y verifica que la respuesta devuelva lo enviado y un id nuevo."""
    payload = {"title": "titulo", "body": "contenido", "userId": 1}
    log.info("POST /posts %s", payload)
    r = requests.post(f"{BASE_URL}/posts", json=payload, headers=HEADERS, timeout=TIMEOUT)
    assert r.status_code == 201  # 201 = creado
    cuerpo = r.json()
    assert cuerpo["title"] == payload["title"]
    assert cuerpo["body"] == payload["body"]
    assert cuerpo["userId"] == payload["userId"]
    assert "id" in cuerpo


def test_delete_elimina_recurso():
    """DELETE: elimina un post; la API responde 200 con un JSON vacío."""
    log.info("DELETE /posts/1")
    r = requests.delete(f"{BASE_URL}/posts/1", headers=HEADERS, timeout=TIMEOUT)
    assert r.status_code == 200
    assert r.json() == {}
