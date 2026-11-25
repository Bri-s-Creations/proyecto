"""
Pruebas de Integración de Endpoints HTTP para FastAPI (TrueShield API).
"""

from pathlib import Path
import sys

directorio_raiz = str(Path(__file__).resolve().parent.parent)
if directorio_raiz not in sys.path:
    sys.path.insert(0, directorio_raiz)

from fastapi.testclient import TestClient
from backend.main import app

cliente = TestClient(app)


def test_endpoint_raiz():
    """Verifica la respuesta del endpoint raíz."""
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert datos.get("sistema") == "TrueShield API"
    assert datos.get("estado") == "operativo"


def test_endpoint_estado():
    """Verifica el endpoint de estado operativo."""
    respuesta = cliente.get("/estado")
    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert datos.get("estado") == "operativo"
    assert datos.get("idioma") == "Español"


def test_endpoint_hechos():
    """Verifica el endpoint de consulta de hechos verificados."""
    respuesta = cliente.get("/hechos")
    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert "universidad_colima" in datos
    assert "fime" in datos
    assert "ciencia_y_tecnologia" in datos


def test_endpoint_evaluar_texto_neutral():
    """Verifica la respuesta completa de la API al auditar un texto neutral."""
    payload = {"texto": "El agua hierve a 100 grados Celsius a nivel del mar."}
    respuesta = cliente.post("/evaluar", json=payload)

    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert datos["semaforo"] == "verde"
    assert "resumen_general" in datos
    assert "observaciones" in datos
    assert "recomendaciones" in datos


def test_endpoint_evaluar_texto_inconsistente():
    """Verifica la detección de contradicción en la API."""
    payload = {"texto": "Víctor Castillo es el actual director de la FIME."}
    respuesta = cliente.post("/evaluar", json=payload)

    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert datos["semaforo"] == "rojo"
    observaciones = datos["observaciones"]
    assert any(o["tipo"] == "Contradicción con Hechos Verificados" for o in observaciones)
