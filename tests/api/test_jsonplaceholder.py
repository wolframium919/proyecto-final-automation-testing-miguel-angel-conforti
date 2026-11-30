import pytest
import requests

from utils.logger import obtener_logger

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"User-Agent": "Mozilla/5.0 (automation-tests)"}
TIMEOUT = 10

log = obtener_logger("api")


def test_get_post_existente():
    log.info("GET /posts/1")
    r = requests.get(f"{BASE_URL}/posts/1", headers=HEADERS, timeout=TIMEOUT)
    assert r.status_code == 200
    cuerpo = r.json()
    assert cuerpo["id"] == 1
    assert {"userId", "id", "title", "body"} <= cuerpo.keys()


def test_get_post_inexistente_devuelve_404():
    log.info("GET /posts/99999")
    r = requests.get(f"{BASE_URL}/posts/99999", headers=HEADERS, timeout=TIMEOUT)
    assert r.status_code == 404


def test_post_crea_recurso():
    payload = {"title": "titulo", "body": "contenido", "userId": 1}
    log.info("POST /posts %s", payload)
    r = requests.post(f"{BASE_URL}/posts", json=payload, headers=HEADERS, timeout=TIMEOUT)
    assert r.status_code == 201
    cuerpo = r.json()
    assert cuerpo["title"] == payload["title"]
    assert cuerpo["body"] == payload["body"]
    assert cuerpo["userId"] == payload["userId"]
    assert "id" in cuerpo


def test_delete_elimina_recurso():
    log.info("DELETE /posts/1")
    r = requests.delete(f"{BASE_URL}/posts/1", headers=HEADERS, timeout=TIMEOUT)
    assert r.status_code == 200
    assert r.json() == {}
