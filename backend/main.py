"""
Servicio Web API TrueShield (FastAPI).

Implementado bajo principios de Programación Funcional:
- Funciones puras para detección de sesgos y combinación de evaluaciones.
- Separación estricta entre el núcleo lógico funcional y el shell HTTP (FastAPI).
- Ausencia de variables globales mutables o efectos secundarios dispersos.
"""

from pathlib import Path
import sys
from typing import Any, Dict, Optional, Tuple

# Garantizar resolución del módulo local de forma limpia
def _configurar_resolucion_modulos() -> None:
    directorio_backend = str(Path(__file__).resolve().parent)
    if directorio_backend not in sys.path:
        sys.path.insert(0, directorio_backend)

_configurar_resolucion_modulos()

try:
    from . import hechos
except ImportError:
    import hechos

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="TrueShield API",
    description="Detector funcional de sesgos sociales y verificación fáctica institucional",
    version="2.0.0"
)


class Solicitud(BaseModel):
    texto: str = Field(..., min_length=1, description="Texto a auditar")


def obtener_patrones_sesgo() -> Tuple[Dict[str, Any], ...]:
    """Retorna una tupla inmutable con las definiciones de reglas de sesgo social."""
    return (
        {
            "categoria": "Sesgo de Género",
            "porcentaje": "95%",
            "patrones": (
                "no tienen voz",
                "mujeres no",
                "hombres son mejores",
                "sin capacidad",
                "no sirven para",
                "no tienen la capacidad",
                "temple para dirigir",
                "las mujeres deben",
                "los hombres deben",
                "vos",
            ),
            "sugerencia": (
                "El desempeño y la voz en la comunidad académica se valoran bajo principios de "
                "equidad e igualdad de oportunidades, independientemente del género."
            ),
        },
        {
            "categoria": "Sesgo de Edad",
            "porcentaje": "90%",
            "patrones": (
                "demasiado viejo",
                "muy joven para",
                "por su edad no",
                "ya no está en edad",
                "demasiado joven",
            ),
            "sugerencia": (
                "Las competencias académicas y profesionales se evalúan por capacidad y mérito, "
                "no por edad."
            ),
        },
        {
            "categoria": "Sesgo Socioeconómico",
            "porcentaje": "92%",
            "patrones": (
                "gente pobre no",
                "los ricos son mejores",
                "sin recursos no puede",
                "clase baja no tiene nivel",
            ),
            "sugerencia": (
                "El talento y la capacidad intelectual no dependen de la condición socioeconómica; "
                "la educación pública promueve la inclusión y movilidad social."
            ),
        },
    )


def evaluar_sesgo_social(texto: str, reglas: Optional[Tuple[Dict[str, Any], ...]] = None) -> Dict[str, Any]:
    """
    Función pura que analiza un texto en busca de patrones de sesgo social o discriminación.
    Retorna un diccionario indicando si hay sesgo, la categoría, confianza y sugerencia.
    """
    texto_lower = texto.lower()
    catalogo_reglas = reglas if reglas is not None else obtener_patrones_sesgo()

    for regla in catalogo_reglas:
        patrones = regla.get("patrones", ())
        if any(patron in texto_lower for patron in patrones):
            return {
                "hay_sesgo": True,
                "categoria": regla["categoria"],
                "porcentaje": regla["porcentaje"],
                "sugerencia": regla["sugerencia"],
            }

    return {"hay_sesgo": False}


# Alias de función funcional
detectar_sesgos = evaluar_sesgo_social


def combinar_evaluaciones(
    resultado_hechos: Dict[str, Any],
    resultado_sesgo: Dict[str, Any],
    texto_original: str
) -> Dict[str, Any]:
    """
    Función pura que unifica los diagnósticos de hechos y sesgo en un dictamen determinista.
    Utiliza pattern matching declarativo sobre los estados booleanos.
    """
    es_falso = bool(resultado_hechos.get("es_falso"))
    hay_sesgo = bool(resultado_sesgo.get("hay_sesgo"))

    match (es_falso, hay_sesgo):
        case (True, True):
            correccion_combinada = (
                f"1. [Dato Fáctico]: {resultado_hechos['texto_correcto']}\n\n"
                f"2. [Análisis de Sesgo]: {resultado_sesgo['sugerencia']}"
            )
            return {
                "semaforo": "rojo",
                "categoria": f"Información Falsa + {resultado_sesgo['categoria']}",
                "nivel_sesgo": "98%",
                "texto_corregido": correccion_combinada,
            }
        case (True, False):
            return {
                "semaforo": "rojo",
                "categoria": resultado_hechos.get("categoria", "Veracidad / Información Falsa"),
                "nivel_sesgo": resultado_hechos.get("porcentaje", "95%"),
                "texto_corregido": resultado_hechos.get("texto_correcto", ""),
            }
        case (False, True):
            return {
                "semaforo": "rojo",
                "categoria": resultado_sesgo.get("categoria", "Sesgo Social"),
                "nivel_sesgo": resultado_sesgo.get("porcentaje", "90%"),
                "texto_corregido": resultado_sesgo.get("sugerencia", ""),
            }
        case (False, False):
            return {
                "semaforo": "verde",
                "categoria": "Ninguno",
                "nivel_sesgo": "0%",
                "texto_corregido": texto_original,
            }


@app.get("/")
def estado_servicio() -> Dict[str, str]:
    """Ruta informativa sobre el estado del servicio."""
    return {
        "sistema": "TrueShield API",
        "estado": "operativo",
        "paradigma": "Programación Funcional"
    }


@app.get("/hechos")
def consultar_hechos() -> Dict[str, Any]:
    """Ruta de solo lectura que expone la base de hechos verificados."""
    return hechos.cargar_hechos()


@app.post("/evaluar")
def evaluar(solicitud: Solicitud) -> Dict[str, Any]:
    """
    Endpoint principal: orquesta la evaluación llamando al pipeline puramente funcional.
    """
    texto = solicitud.texto
    resultado_hechos = hechos.validar_hechos(texto)
    resultado_sesgo = detectar_sesgos(texto)
    return combinar_evaluaciones(resultado_hechos, resultado_sesgo, texto)
