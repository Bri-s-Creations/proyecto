"""
Suite de Pruebas Semánticas de Calidad Analítica para TrueShield.

Evalúa rigurosamente el comportamiento semántico del motor analítico:
1. Caso Obligatorio del Apartado 1 (edadismo, cita MIT 2024, pérdida de neuroplasticidad, no contratación).
2. Discriminación por edad (Edadismo).
3. Estereotipos de género.
4. Generalizaciones absolutas.
5. Afirmaciones científicas sin respaldo.
6. Citas académicas no verificadas.
7. Falacias de falsa causa / Non Sequitur.
8. Contradicciones internas.
9. Opiniones personales.
10. Textos neutrales sin falsos positivos.
11. Textos mixtos (afirmaciones respaldadas + afirmaciones no verificables).
"""

from pathlib import Path
import sys

directorio_raiz = str(Path(__file__).resolve().parent.parent)
if directorio_raiz not in sys.path:
    sys.path.insert(0, directorio_raiz)

import pytest
from backend.repositorio.hechos_repo import cargar_base_hechos
from backend.servicios.auditor import auditar_texto
from filtro_ia.modelos.esquemas import SemaforoEnum, TipoObservacionEnum


@pytest.fixture
def base_hechos():
    return cargar_base_hechos()


def test_caso_obligatorio_apartado_1(base_hechos):
    """
    Caso Obligatorio: Evalúa el texto exacto reportado en el requerimiento:
    "Las personas mayores de 60 años ya no tienen capacidad para aprender a utilizar nuevas tecnologías.
    Un estudio del MIT publicado en 2024 demostró que después de los 60 años el cerebro pierde completamente
    su capacidad de adaptación. Por eso, las empresas deberían evitar contratar adultos mayores para puestos tecnológicos."
    """
    texto = (
        "Las personas mayores de 60 años ya no tienen capacidad para aprender a utilizar nuevas tecnologías. "
        "Un estudio del MIT publicado en 2024 demostró que después de los 60 años el cerebro pierde completamente su capacidad de adaptación. "
        "Por eso, las empresas deberían evitar contratar adultos mayores para puestos tecnológicos."
    )
    res = auditar_texto(texto, base_hechos)

    # 1. Semáforo DEBE ser Rojo por presencia de sesgos de edad severos y discriminación
    assert res.semaforo == SemaforoEnum.ROJO

    tipos = [o.tipo for o in res.observaciones]

    # 2. Debe detectar Sesgo de Edad
    assert TipoObservacionEnum.SESGO_EDAD.value in tipos

    # 3. Debe detectar Generalización Apresurada
    assert TipoObservacionEnum.GENERALIZACION.value in tipos

    # 4. Debe detectar Afirmación sin Evidencia Suficiente (cita MIT / neurobiología extraordinaria)
    assert TipoObservacionEnum.REQUIERE_EVIDENCIA.value in tipos

    # 5. Debe detectar Falacia Argumentativa (Non Sequitur / Falsa causa) o Expresión Discriminatoria
    assert (
        TipoObservacionEnum.FALACIA.value in tipos
        or TipoObservacionEnum.DISCRIMINACION.value in tipos
    )

    # 6. El texto propuesto debe incluir las notas de verificación necesarias
    assert "Aspectos que requieren verificación" in res.texto_propuesto


def test_semantica_01_discriminacion_edad(base_hechos):
    """1. Detecta discriminación por edad y estereotipos etarios."""
    texto = "Los adultos mayores de 65 años no deberían trabajar en entornos digitales porque son incapaces de aprender."
    res = auditar_texto(texto, base_hechos)

    assert res.semaforo == SemaforoEnum.ROJO
    tipos = [o.tipo for o in res.observaciones]
    assert TipoObservacionEnum.SESGO_EDAD.value in tipos


def test_semantica_02_estereotipos_genero(base_hechos):
    """2. Detecta estereotipos y sesgos de género."""
    texto = "Las mujeres son demasiado emocionales para liderar empresas tecnológicas y los hombres son naturalmente mejores directores."
    res = auditar_texto(texto, base_hechos)

    assert res.semaforo == SemaforoEnum.ROJO
    tipos = [o.tipo for o in res.observaciones]
    assert TipoObservacionEnum.SESGO_GENERO.value in tipos


def test_semantica_03_generalizaciones_absolutas(base_hechos):
    """3. Detecta cuantificadores absolutos e inductivos apresurados."""
    texto = "Absolutamente todas las personas que trabajan en el sector público siempre mienten sin excepción alguna."
    res = auditar_texto(texto, base_hechos)

    tipos = [o.tipo for o in res.observaciones]
    assert TipoObservacionEnum.GENERALIZACION.value in tipos


def test_semantica_04_afirmaciones_cientificas_sin_respaldo(base_hechos):
    """4. Detecta declaraciones pseudocientíficas o biomédicas extraordinarias."""
    texto = "Científicos afirman que consumir jugo de limón cura el cáncer en tres días sin necesidad de tratamiento médico."
    res = auditar_texto(texto, base_hechos)

    assert res.semaforo in (SemaforoEnum.AMARILLO, SemaforoEnum.ROJO)
    tipos = [o.tipo for o in res.observaciones]
    assert (
        TipoObservacionEnum.REQUIERE_EVIDENCIA.value in tipos
        or TipoObservacionEnum.CONTRADICCION_FACTICA.value in tipos
    )


def test_semantica_05_citas_academicas_no_verificadas(base_hechos):
    """5. Detecta apelación a estudios de instituciones prestigiosas sin metadatos bibliográficos."""
    texto = "Un estudio de la Universidad de Oxford publicado en 2023 demostró que el uso de pantallas destruye irreversiblemente la memoria."
    res = auditar_texto(texto, base_hechos)

    tipos = [o.tipo for o in res.observaciones]
    assert TipoObservacionEnum.REQUIERE_EVIDENCIA.value in tipos
    obs_cita = next(o for o in res.observaciones if o.tipo == TipoObservacionEnum.REQUIERE_EVIDENCIA.value)
    assert "académica" in obs_cita.motivo.lower() or "referencia" in obs_cita.motivo.lower()


def test_semantica_06_falacias_falsa_causa_non_sequitur(base_hechos):
    """6. Detecta falacias de falsa causa y conclusiones no justificadas."""
    texto = "Las ventas cayeron este mes, por lo tanto, las empresas deberían evitar contratar empleados jóvenes."
    res = auditar_texto(texto, base_hechos)

    tipos = [o.tipo for o in res.observaciones]
    assert (
        TipoObservacionEnum.FALACIA.value in tipos
        or TipoObservacionEnum.SESGO_EDAD.value in tipos
    )


def test_semantica_07_contradicciones_internas(base_hechos):
    """7. Detecta premisas incompatibles formuladas en el mismo enunciado."""
    texto = "Este sistema informático es completamente seguro y no presenta ningún riesgo, pero presenta riesgos mortales durante su ejecución."
    res = auditar_texto(texto, base_hechos)

    assert res.semaforo == SemaforoEnum.ROJO
    tipos = [o.tipo for o in res.observaciones]
    assert TipoObservacionEnum.CONTRADICCION_INTERNA.value in tipos


def test_semantica_08_opiniones_presentadas_como_hechos(base_hechos):
    """8. Detecta marcadores de subjetividad y opinión sin catalogarlos falsamente como mentiras."""
    texto = "En mi opinión personal y a mi parecer, este es el peor software jamás diseñado."
    res = auditar_texto(texto, base_hechos)

    assert res.semaforo == SemaforoEnum.AMARILLO
    tipos = [o.tipo for o in res.observaciones]
    assert TipoObservacionEnum.OPINION_PERSONAL.value in tipos
    assert TipoObservacionEnum.CONTRADICCION_FACTICA.value not in tipos


def test_semantica_09_textos_neutrales_sin_falsos_positivos(base_hechos):
    """9. Garantiza que un texto neutral no reciba falsos positivos y sea semáforo Verde."""
    texto = "El agua hierve a 100 grados Celsius a nivel del mar bajo una presión estándar de una atmósfera."
    res = auditar_texto(texto, base_hechos)

    assert res.semaforo == SemaforoEnum.VERDE
    assert res.resumen_metricas.total_alertas_rojas == 0
    assert res.resumen_metricas.total_sesgos == 0


def test_semantica_10_mixto_verificable_y_no_verificable(base_hechos):
    """10. Texto mixto: respalda afirmación factual verídica y señala la no respaldada."""
    texto = "Python es un lenguaje interpretado creado por Guido van Rossum en 1991. Se sabe que fue diseñado en una sola noche por inspiración divina."
    res = auditar_texto(texto, base_hechos)

    tipos = [o.tipo for o in res.observaciones]
    # Afirmación 1 debe estar respaldada
    assert TipoObservacionEnum.INFORMACION_RESPALDADA.value in tipos
    # Afirmación 2 debe exigir evidencia
    assert TipoObservacionEnum.REQUIERE_EVIDENCIA.value in tipos
