"""
Evaluador Funcional de Requisitos de Evidencia y Contexto.

Detecta apelaciones vagas a autoridades anónimas, afirmaciones extraordinarias
sin respaldo o fragmentos numéricos aislados que carecen de contexto de referencia.
"""

import re
from typing import Tuple
from filtro_ia.modelos.esquemas import ObservacionDetalle, TipoObservacionEnum


def evaluar_necesidad_evidencia_en_fragmento(fragmento: str) -> Tuple[ObservacionDetalle, ...]:
    """
    Función pura que analiza si una afirmación requiere respaldo probatorio o contexto adicional.
    """
    fragmento_limpio = fragmento.strip()
    fragmento_lower = fragmento_limpio.lower()
    hallazgos = []

    # 1. Apelación a autoridad anónima o consenso no especificado sin cita
    patrones_autoridad_vaga = (
        r"\bcient[ií]ficos\s+(afirman|aseguran|demuestran|descubrieron)\s+que\b",
        r"\bestudios\s+(demuestran|revelan|comprueban)\s+que\b",
        r"\bexpertos\s+(se[ñn]alan|coinciden|aseguran)\s+que\b",
        r"\btodo\s+el\s+mundo\s+sabe\s+que\b",
        r"\best[aá]\s+(cient[ií]ficamente\s+)?comprobado\s+que\b",
        r"\bse\s+sabe\s+que\b",
    )

    for patron in patrones_autoridad_vaga:
        if re.search(patron, fragmento_lower):
            hallazgos.append(
                ObservacionDetalle(
                    fragmento=fragmento_limpio,
                    tipo=TipoObservacionEnum.REQUIERE_EVIDENCIA.value,
                    nivel_severidad="Media",
                    explicacion="Se alude a una autoridad genérica o consenso científico sin proporcionar la fuente, año, metodología ni referencia contrastable.",
                    motivo="Apelación vaga a la autoridad (fuente anónima) como sustituto de evidencia verificable.",
                    evidencia="Carencia de citas bibliográficas, nombres de investigadores o publicaciones específicas.",
                    fuentes=["Criterios Metodológicos de Divulgación Científica"],
                    sugerencia="Especifique quiénes son los autores, el estudio, la institución y el año de publicación que respaldan la afirmación."
                )
            )
            break

    # 2. Afirmaciones extraordinarias sin respaldo científico demostrable (ej. curas milagrosas en días)
    patrones_extraordinarios = (
        r"\bcura\s+(el\s+)?c[aá]ncer\s+en\s+(tres|3|\d+)\s+d[ií]as\b",
        r"\bremedio\s+milagroso\s+para\s+curar\b",
        r"\bcura\s+definitiva\s+y\s+secreta\b",
        r"\bsolución\s+mágica\s+para\b",
    )

    for patron in patrones_extraordinarios:
        if re.search(patron, fragmento_lower):
            hallazgos.append(
                ObservacionDetalle(
                    fragmento=fragmento_limpio,
                    tipo=TipoObservacionEnum.REQUIERE_EVIDENCIA.value,
                    nivel_severidad="Alta",
                    explicacion="Se formula una aseveración médica o terapéutica extraordinaria que no cuenta con sustento en la literatura científica aprobada.",
                    motivo="Principio de Sagan: 'Afirmaciones extraordinarias requieren evidencias extraordinarias'.",
                    evidencia="Las directrices de la OMS y oncología internacional desmienten la existencia de curas caseras instantáneas para patologías oncológicas.",
                    fuentes=["Organización Mundial de la Salud (OMS)", "Sociedad Americana de Oncología Clínica"],
                    sugerencia="Absténgase de difundir tratamientos no validados clínicamente; contraste la información con organismos médicos reconocidos."
                )
            )
            break

    # 3. Fragmentos que requieren contexto imprescindible (ej. métricas o porcentajes huérfanos)
    patrones_falta_contexto = (
        r"\b(la\s+tasa|el\s+porcentaje|el\s+índice|el\s+indice)\s+(aument[oó]|creci[oó]|subi[oó]|baj[oó]|cay[oó]|disminuy[oó])\s+(un\s+)?\d+%\.?$",
        r"^(la\s+tasa\s+aument[oó]\s+un\s+\d+%.?)$",
        r"\bse\s+perdieron\s+millones\b",
        r"\baument[oó]\s+significativamente\s+sin\s+especificar\b",
    )

    for patron in patrones_falta_contexto:
        if re.search(patron, fragmento_lower):
            hallazgos.append(
                ObservacionDetalle(
                    fragmento=fragmento_limpio,
                    tipo=TipoObservacionEnum.REQUIERE_CONTEXTO.value,
                    nivel_severidad="Media",
                    explicacion="El dato cuantitativo se presenta de forma aislada sin especificar el período temporal, la población objetivo ni la línea base de comparación.",
                    motivo="Ausencia de marco contextual comparativo (año base, indicador exacto, geografía o muestra).",
                    evidencia="La expresión numérica carece de delimitación metodológica.",
                    fuentes=["Estándares Internacionales de Estadística y Comunicación de Datos"],
                    sugerencia="Indique respecto a qué período o magnitud base se calculó la variación (ejemplo: 'La tasa de desempleo aumentó un 15% respecto al primer trimestre de 2024')."
                )
            )
            break

    return tuple(hallazgos)
