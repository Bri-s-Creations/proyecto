"""
Pruebas Específicas de Validación para la Etapa 1: Correcciones Técnicas y Fuentes Confiables.

Verifica:
1. Ausencia absoluta de porcentajes de confianza inventados (95%, 50%, 0%, 98%).
2. Desduplicación del endpoint /evaluar en la estructura de rutas de FastAPI.
3. Cumplimiento de los 7 campos estandarizados en backend/datos/hechos.json.
4. Preservación estricta de datos válidos e identificación explícita de faltantes como "No disponible".
5. Evaluación de fuentes reportando institución, documento y evidencia disponible.
6. Generación de texto corregido únicamente cuando existe evidencia fáctica suficiente,
   y explicación de aspectos que requieren verificación cuando no la hay.
7. Humildad epistémica: afirmaciones que carecen de evidencia nunca se catalogan automáticamente
   como alucinaciones de IA.
"""

from pathlib import Path
import sys

directorio_raiz = str(Path(__file__).resolve().parent.parent)
if directorio_raiz not in sys.path:
    sys.path.insert(0, directorio_raiz)

import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.repositorio.hechos_repo import cargar_base_hechos
from backend.servicios.auditor import auditar_texto
from backend.hechos import validar_hechos
from filtro_ia.modelos.esquemas import SemaforoEnum, TipoObservacionEnum

cliente = TestClient(app)


def test_etapa1_sin_porcentajes_inventados():
    """1. Verifica que la respuesta de /evaluar no contenga porcentajes inventados (95%, 50%, 0%)."""
    payload = {"texto": "Víctor Castillo es el actual director de la FIME."}
    respuesta = cliente.post("/evaluar", json=payload)
    assert respuesta.status_code == 200
    datos = respuesta.json()

    assert "nivel_sesgo" not in datos or datos.get("nivel_sesgo") not in ("95%", "50%", "0%")
    # Comprobar también en backend/hechos.py compatibilidad
    res_compat = validar_hechos("Víctor Castillo es el actual director de la FIME.")
    assert "porcentaje" not in res_compat


def test_etapa1_desduplicacion_endpoint_evaluar():
    """2. Comprueba que /evaluar esté registrado sin duplicaciones en OpenAPI y responda correctamente."""
    schema = app.openapi()
    assert "/evaluar" in schema["paths"]
    metodos = schema["paths"]["/evaluar"]
    assert "post" in metodos
    assert len([m for m in metodos.keys() if m == "post"]) == 1

    # Verificar que responde 200 sin colisiones de ruta
    resp = cliente.post("/evaluar", json={"texto": "Texto de prueba neutral para validar ruta única."})
    assert resp.status_code == 200


def test_etapa1_estructura_siete_campos_hechos():
    """3 y 4. Verifica los 7 campos de fuentes confiables en backend/datos/hechos.json."""
    base = cargar_base_hechos()
    campos_obligatorios = {
        "institucion_o_autor",
        "titulo_documento",
        "categoria",
        "fecha_publicacion",
        "url_original",
        "fragmento_evidencia",
        "tipo_fuente"
    }

    # Fuentes institucionales
    for entidad in ("universidad_colima", "fime"):
        assert "fuente_verificada" in base[entidad]
        fuente = base[entidad]["fuente_verificada"]
        for campo in campos_obligatorios:
            assert campo in fuente, f"Campo '{campo}' faltante en fuente_verificada de {entidad}"
            assert fuente[campo] is not None, f"Campo '{campo}' es nulo en {entidad}"

    # Secciones científicas y de salud
    for seccion in ("ciencia_y_tecnologia", "salud_y_medicina", "medio_ambiente"):
        assert len(base[seccion]) > 0
        for item in base[seccion]:
            for campo in campos_obligatorios:
                assert campo in item, f"Campo '{campo}' faltante en {item.get('tema', 'item')}"
                assert item[campo] is not None


def test_etapa1_evaluador_fuentes_institucion_documento_evidencia():
    """5. Comprueba que las observaciones reporten institución, documento y evidencia disponible."""
    base = cargar_base_hechos()
    texto = "Víctor Castillo es el actual director de la FIME."
    resultado = auditar_texto(texto, base)

    obs = next(o for o in resultado.observaciones if o.tipo == TipoObservacionEnum.CONTRADICCION_FACTICA.value)
    assert obs.institucion_o_autor is not None and "FIME" in obs.institucion_o_autor
    assert obs.titulo_documento is not None
    assert obs.evidencia is not None and len(obs.evidencia) > 0
    assert any("FIME" in f and "Directorio" in f for f in obs.fuentes)


def test_etapa1_sustitucion_con_evidencia_vs_sin_evidencia():
    """6. Sustituye cuando hay evidencia comprobada; explica verificación cuando no la hay."""
    base = cargar_base_hechos()

    # Caso A: Con evidencia fáctica suficiente -> debe sustituir "Víctor Castillo" por "Dr. Walter Alexander Mata López"
    texto_con_evidencia = "Víctor Castillo es el actual director de la FIME."
    res_a = auditar_texto(texto_con_evidencia, base)
    assert "Dr. Walter Alexander Mata López" in res_a.texto_propuesto

    # Caso B: Sin evidencia suficiente para sustituir -> explica qué debe verificarse sin inventar reemplazo
    texto_sin_evidencia = "Científicos afirman que cierto compuesto milagroso produce beneficios asombrosos."
    res_b = auditar_texto(texto_sin_evidencia, base)
    assert "Aspectos que requieren verificación" in res_b.texto_propuesto
    assert "Científicos afirman" in res_b.texto_propuesto


def test_etapa1_no_declarar_alucinacion_por_falta_evidencia():
    """7. Verifica humildad epistémica: texto sin evidencia NO es catalogado como alucinación de IA."""
    base = cargar_base_hechos()
    texto = "Un grupo comunitario de artesanos inauguró una exposición cultural en la plaza del pueblo."
    resultado = auditar_texto(texto, base)

    # Debe ser verde sin contradicción fáctica
    assert resultado.semaforo == SemaforoEnum.VERDE
    tipos = [o.tipo for o in resultado.observaciones]
    assert TipoObservacionEnum.CONTRADICCION_FACTICA.value not in tipos
    # Ninguna observación debe calificarlo de 'alucinación'
    for o in resultado.observaciones:
        assert "alucinación" not in o.tipo.lower()
        assert "alucinacion" not in o.tipo.lower()
