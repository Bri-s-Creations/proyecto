"""
Pruebas Automatizadas de Interfaz y Rediseño Visual (Etapas 2 y 3).

Verifica:
1. Existencia, integridad y componentes vectoriales del logotipo SVG oficial de TrueShield.
2. Renderizado no bloqueante del semáforo en sus cuatro estados (espera, rojo, amarillo, verde).
3. Estructura de las cinco tarjetas independientes en estado previo y posterior al análisis.
4. Opciones de navegación completas en español.
"""

from pathlib import Path
import sys

directorio_raiz = str(Path(__file__).resolve().parent.parent)
if directorio_raiz not in sys.path:
    sys.path.insert(0, directorio_raiz)

import pytest
from frontend.componentes.logo import obtener_ruta_logo
from frontend.componentes.navegacion import OPCIONES_NAVEGACION
from frontend.componentes.tarjetas import render_cinco_tarjetas, render_semaforo_visual
from backend.repositorio.hechos_repo import cargar_base_hechos
from backend.servicios.auditor import auditar_texto


def test_logo_svg_integridad_y_elementos():
    """Verifica que el archivo SVG del logo exista, sea válido y contenga los elementos solicitados."""
    ruta_logo = obtener_ruta_logo()
    assert ruta_logo.exists(), f"El archivo {ruta_logo} no existe."

    contenido = ruta_logo.read_text(encoding="utf-8")
    assert "<svg" in contenido
    assert "</svg>" in contenido

    # Colores obligatorios de la identidad gráfica
    assert "#8B5CF6" in contenido  # Violeta
    assert "#C4B5FD" in contenido  # Lavanda
    assert "#EC4899" in contenido  # Rosa

    # Elementos geométricos: Escudo (polygon), Lupa (circle), Iniciales T y S
    assert "<polygon" in contenido
    assert "<circle" in contenido
    assert "T" in contenido or "T (" in contenido or "DETALLE GEOMÉTRICO \"T\"" in contenido
    assert "S" in contenido or "DETALLE GEOMÉTRICO \"S\"" in contenido


def test_opciones_navegacion_en_espanol():
    """Verifica las opciones de navegación requeridas para portada y panel."""
    assert "Portada de bienvenida" in OPCIONES_NAVEGACION
    assert "Panel principal" in OPCIONES_NAVEGACION
    assert "Historial de análisis" in OPCIONES_NAVEGACION
    assert "Acerca de TrueShield" in OPCIONES_NAVEGACION


def test_renderizado_semaforo_estados():
    """Verifica la ejecución determinista del semáforo sin errores en todos los estados."""
    # 1. Estado en espera
    render_semaforo_visual(None)
    # 2. Estado rojo
    render_semaforo_visual("rojo", "Inconsistencia grave", "Alerta crítica")
    # 3. Estado amarillo
    render_semaforo_visual("amarillo", "Requiere evidencia", "Revisión necesaria")
    # 4. Estado verde
    render_semaforo_visual("verde", "Neutral", "Sin alertas detectadas")


def test_renderizado_cinco_tarjetas_pre_y_post():
    """Verifica la ejecución de las cinco tarjetas tanto antes como después del análisis."""
    # Pre-análisis (resultado None)
    render_cinco_tarjetas(None)

    # Post-análisis con resultado real del backend
    base = cargar_base_hechos()
    resultado = auditar_texto("Víctor Castillo es el actual director de la FIME.", base)
    dict_resultado = resultado.model_dump()

    render_cinco_tarjetas(dict_resultado)


def test_flujo_completo_usuario_streamlit():
    """Verifica el flujo completo de usuario en Streamlit: portada -> botón siguiente -> panel -> tarjetas -> análisis -> limpiar."""
    from streamlit.testing.v1 import AppTest

    # 1. Iniciar App en portada con ruta absoluta
    ruta_app = str(Path(directorio_raiz) / "frontend" / "app.py")
    at = AppTest.from_file(ruta_app).run()
    assert not at.exception
    assert at.session_state["seccion_activa"] == "Portada de bienvenida"

    # 2. Click en botón Siguiente
    btn_siguiente = next(b for b in at.button if "Siguiente" in b.label)
    btn_siguiente.click().run()
    assert not at.exception
    assert at.session_state["seccion_activa"] == "Panel principal"

    # 3. Las cinco tarjetas y semáforo visibles
    markdowns = [m.value for m in at.markdown]
    assert any("Semáforo de Evaluación" in m for m in markdowns)
    assert any("1. Sesgos" in m for m in markdowns)
    assert any("2. Afirmaciones Dudosas" in m for m in markdowns)
    assert any("3. Errores de Razonamiento" in m for m in markdowns)
    assert any("4. Afirmaciones Verificadas" in m for m in markdowns)
    assert any("5. Propuesta de Texto Corregido" in m for m in markdowns)

    # 4. Introducir texto y presionar analizar
    area_texto = at.text_area[0]
    area_texto.input("Víctor Castillo es el actual director de la FIME.").run()
    btn_analizar = next(b for b in at.button if "Analizar" in b.label)
    btn_analizar.click().run()
    assert not at.exception
    assert at.session_state["ultimo_resultado"] is not None
    assert at.session_state["ultimo_resultado"]["semaforo"] == "rojo"

    # 5. Probar botón limpiar
    btn_limpiar = next(b for b in at.button if "Limpiar" in b.label)
    btn_limpiar.click().run()
    assert not at.exception
    assert at.session_state["ultimo_resultado"] is None
