"""
Evaluador Funcional de Opiniones Personales y Juicios Subjetivos.

Identifica marcadores lingüísticos de opinión propia frente a aserciones fácticas.
"""

import re
from typing import Tuple
from filtro_ia.modelos.esquemas import ObservacionDetalle, TipoObservacionEnum


def obtener_marcadores_opinion() -> Tuple[dict, ...]:
    """Retorna los patrones identificadores de declaraciones de opinión subjetiva."""
    return (
        {
            "patrones": (
                r"\ben\s+mi\s+opini[oó]n\b",
                r"\ba\s+mi\s+(parecer|juicio|criterio)\b",
                r"\bdesde\s+mi\s+punto\s+de\s+vista\b",
                r"\byo\s+(creo|pienso|considero|siento)\s+que\b",
                r"\bme\s+parece\s+que\b",
                r"\bpara\s+m[ií],?\s+el\s+color\b",
                r"\bpara\s+m[ií],?\s+(es|resulta|son)\b",
                r"\bconsidero\s+personalmente\b",
                r"\ba\s+t[ií]tulo\s+personal\b",
                r"\bmi\s+preferencia\s+es\b",
            ),
            "explicacion": "El fragmento expresa un punto de vista subjetivo, preferencia personal o juicio de valor, no una aserción fáctica universalmente contrastable.",
            "motivo": "Presencia explícita de marcadores epistémicos de subjetividad en primera persona.",
            "sugerencia": "Si el propósito del texto es informativo u objetivo, delimite claramente la opinión subjetiva o acompáñela de criterios empíricos de evaluación."
        },
    )


def evaluar_opiniones_en_fragmento(fragmento: str) -> Tuple[ObservacionDetalle, ...]:
    """
    Función pura que identifica expresiones de opinión personal en el fragmento.
    """
    fragmento_limpio = fragmento.strip()
    fragmento_lower = fragmento_limpio.lower()
    catalogo = obtener_marcadores_opinion()

    hallazgos = []
    for regla in catalogo:
        for patron in regla["patrones"]:
            if re.search(patron, fragmento_lower):
                hallazgos.append(
                    ObservacionDetalle(
                        fragmento=fragmento_limpio,
                        tipo=TipoObservacionEnum.OPINION_PERSONAL.value,
                        nivel_severidad="Baja",
                        explicacion=regla["explicacion"],
                        motivo=regla["motivo"],
                        evidencia="Detección de marcadores discursivos de subjetividad y perspectiva individual.",
                        fuentes=["Análisis del Discurso y Epistemología Lingüística"],
                        sugerencia=regla["sugerencia"]
                    )
                )
                break

    return tuple(hallazgos)
