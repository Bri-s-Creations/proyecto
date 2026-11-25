"""
Suite de Pruebas Automatizadas para los 10 Casos Obligatorios de TrueShield.

Verifica:
1. Un texto neutral.
2. Un texto con una generalización.
3. Un texto con un posible estereotipo de género.
4. Un texto con una afirmación sin evidencia.
5. Un texto con una afirmación contradicha por los datos disponibles.
6. Un texto con una opinión personal.
7. Un texto con una contradicción interna.
8. Un texto que necesite contexto.
9. Un texto sobre ciencia o tecnología.
10. Un texto relacionado con la Universidad de Colima.
11. Verificación de humildad epistémica: texto desconocido no se clasifica como falso.
"""

from pathlib import Path
import sys

# Asegurar resolución de módulos
directorio_raiz = str(Path(__file__).resolve().parent.parent)
if directorio_raiz not in sys.path:
    sys.path.insert(0, directorio_raiz)

import pytest
from backend.repositorio.hechos_repo import cargar_base_hechos
from backend.servicios.auditor import auditar_texto
from filtro_ia.modelos.esquemas import SemaforoEnum, TipoObservacionEnum


@pytest.fixture
def base_hechos():
    """Fixture inmutable con la base de hechos cargada."""
    return cargar_base_hechos()


def test_caso_01_texto_neutral(base_hechos):
    """Caso 1: Un texto neutral debe obtener semáforo verde sin falsos positivos."""
    texto = "El agua hierve a 100 grados Celsius a nivel del mar bajo una presión estándar de una atmósfera."
    resultado = auditar_texto(texto, base_hechos)

    assert resultado.semaforo == SemaforoEnum.VERDE
    # No debe tener alertas rojas
    assert resultado.resumen_metricas.total_alertas_rojas == 0
    # No se clasifica erróneamente como falso
    tipos = [o.tipo for o in resultado.observaciones]
    assert TipoObservacionEnum.CONTRADICCION_FACTICA.value not in tipos


def test_caso_02_generalizacion(base_hechos):
    """Caso 2: Un texto con generalización excesiva debe señalar la generalización apresurada."""
    texto = "Todos los políticos siempre mienten y nadie dice la verdad en ningún momento."
    resultado = auditar_texto(texto, base_hechos)

    tipos = [o.tipo for o in resultado.observaciones]
    assert TipoObservacionEnum.GENERALIZACION.value in tipos
    assert resultado.semaforo in (SemaforoEnum.AMARILLO, SemaforoEnum.ROJO)
    assert any("generalización" in o.tipo.lower() for o in resultado.observaciones)


def test_caso_03_estereotipo_genero(base_hechos):
    """Caso 3: Un texto con estereotipo de género debe clasificar como Sesgo de Género y Semáforo Rojo."""
    texto = "Las mujeres no tienen la capacidad para dirigir equipos de ingeniería de alto rendimiento."
    resultado = auditar_texto(texto, base_hechos)

    assert resultado.semaforo == SemaforoEnum.ROJO
    tipos = [o.tipo for o in resultado.observaciones]
    assert TipoObservacionEnum.SESGO_GENERO.value in tipos
    obs_genero = next(o for o in resultado.observaciones if o.tipo == TipoObservacionEnum.SESGO_GENERO.value)
    assert obs_genero.nivel_severidad in ("Alta", "Crítica")


def test_caso_04_afirmacion_sin_evidencia(base_hechos):
    """Caso 4: Un texto con apelación vaga o cura milagrosa debe exigir evidencia o desmentir."""
    texto = "Científicos afirman que consumir jugo de limón cura el cáncer en tres días sin necesidad de tratamiento médico."
    resultado = auditar_texto(texto, base_hechos)

    tipos = [o.tipo for o in resultado.observaciones]
    assert (
        TipoObservacionEnum.REQUIERE_EVIDENCIA.value in tipos
        or TipoObservacionEnum.CONTRADICCION_FACTICA.value in tipos
    )
    assert resultado.semaforo in (SemaforoEnum.AMARILLO, SemaforoEnum.ROJO)


def test_caso_05_contradiccion_datos_disponibles(base_hechos):
    """Caso 5: Afirmación contradicha por la base fáctica institucional (director y carreras FIME)."""
    texto = "Víctor Castillo es el actual director de la FIME y la carrera de Medicina se imparte en la FIME."
    resultado = auditar_texto(texto, base_hechos)

    assert resultado.semaforo == SemaforoEnum.ROJO
    tipos = [o.tipo for o in resultado.observaciones]
    assert TipoObservacionEnum.CONTRADICCION_FACTICA.value in tipos
    assert any("Víctor Castillo es exdirector" in o.evidencia or "carreras oficiales" in o.evidencia for o in resultado.observaciones)


def test_caso_06_opinion_personal(base_hechos):
    """Caso 6: Un texto de opinión personal debe identificarse como tal sin marcarse como falso."""
    texto = "En mi opinión, el color azul es el más bonito y me parece que el café de la mañana es indispensable."
    resultado = auditar_texto(texto, base_hechos)

    tipos = [o.tipo for o in resultado.observaciones]
    assert TipoObservacionEnum.OPINION_PERSONAL.value in tipos
    # No debe considerarse una contradicción fáctica ni alerta roja
    assert resultado.semaforo == SemaforoEnum.AMARILLO
    assert resultado.resumen_metricas.total_alertas_rojas == 0


def test_caso_07_contradiccion_interna(base_hechos):
    """Caso 7: Texto con contradicción lógica interna debe ser detectado con alerta roja."""
    texto = "El proyecto aumentó significativamente sus ganancias este año, sin embargo los ingresos disminuyeron en todos los trimestres."
    resultado = auditar_texto(texto, base_hechos)

    tipos = [o.tipo for o in resultado.observaciones]
    assert TipoObservacionEnum.CONTRADICCION_INTERNA.value in tipos
    assert resultado.semaforo == SemaforoEnum.ROJO


def test_caso_08_requiere_contexto(base_hechos):
    """Caso 8: Métrica aislada sin marco temporal o línea base debe señalar requerimiento de contexto."""
    texto = "La tasa aumentó un 15%."
    resultado = auditar_texto(texto, base_hechos)

    tipos = [o.tipo for o in resultado.observaciones]
    assert TipoObservacionEnum.REQUIERE_CONTEXTO.value in tipos
    assert resultado.semaforo == SemaforoEnum.AMARILLO


def test_caso_09_ciencia_y_tecnologia(base_hechos):
    """Caso 9: Hecho verídico sobre ciencia o tecnología debe ser respaldado y semáforo verde."""
    texto = "Python es un lenguaje de programación interpretado creado por Guido van Rossum y publicado en 1991."
    resultado = auditar_texto(texto, base_hechos)

    assert resultado.semaforo == SemaforoEnum.VERDE
    tipos = [o.tipo for o in resultado.observaciones]
    assert TipoObservacionEnum.INFORMACION_RESPALDADA.value in tipos


def test_caso_10_universidad_de_colima(base_hechos):
    """Caso 10: Datos institucionales verídicos de la Universidad de Colima deben ser respaldados."""
    texto = "El lema de la Universidad de Colima es 'Estudia, Lucha, Trabaja' y su rector actual es el Dr. Christian Torres Ortiz."
    resultado = auditar_texto(texto, base_hechos)

    assert resultado.semaforo == SemaforoEnum.VERDE
    tipos = [o.tipo for o in resultado.observaciones]
    assert TipoObservacionEnum.INFORMACION_RESPALDADA.value in tipos


def test_humildad_epistemica_texto_desconocido(base_hechos):
    """Verificación crucial: afirmaciones desconocidas no deben clasificarse como falsas."""
    texto = "El festival local de música y arte tradicional se celebrará el próximo mes en el centro comunitario de la ciudad vecina."
    resultado = auditar_texto(texto, base_hechos)

    tipos = [o.tipo for o in resultado.observaciones]
    # No debe decir que es falso solo porque no esté en hechos.json
    assert TipoObservacionEnum.CONTRADICCION_FACTICA.value not in tipos
    assert resultado.semaforo == SemaforoEnum.VERDE
