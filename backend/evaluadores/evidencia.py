"""
Evaluador Funcional de Requisitos de Evidencia y Contexto.

Detecta:
- Citas académicas no verificadas o apelaciones a estudios institucionales sin ficha bibliográfica.
- Aseveraciones extraordinarias o pseudocientíficas no sustentadas.
- Apelaciones vagas a autoridades anónimas.
- Métricas y datos aislados sin contexto de referencia.
"""

import re
from typing import Tuple
from filtro_ia.modelos.esquemas import ObservacionDetalle, TipoObservacionEnum


def evaluar_necesidad_evidencia_en_fragmento(fragmento: str) -> Tuple[ObservacionDetalle, ...]:
    """
    Función pura que analiza si una afirmación requiere respaldo probatorio, cita académica
    o contexto metodológico adicional.
    """
    fragmento_limpio = fragmento.strip()
    fragmento_lower = fragmento_limpio.lower()
    hallazgos = []

    # 1. Citas académicas / estudios institucionales no verificados o genéricos
    patron_cita_academica = (
        r"\bun\s+estudio\s+(del?|de\s+la)\s+([A-ZÁÉÍÓÚ\w\s]+?)\s*(publicado\s+en\s+\d{4})?\s+(demostr[oó]|comprob[oó]|revel[oó]|concluy[oó]|afirma|se[ñn]ala)\s+que\b"
    )
    if re.search(patron_cita_academica, fragmento, re.IGNORECASE):
        hallazgos.append(
            ObservacionDetalle(
                fragmento=fragmento_limpio,
                tipo=TipoObservacionEnum.REQUIERE_EVIDENCIA.value,
                nivel_severidad="Alta",
                explicacion="Se alude a una investigación académica o institución de prestigio (ej. MIT, Harvard) sin proporcionar el título formal del artículo, autores, identificador DOI ni publicación contrastable.",
                motivo="Cita académica o institucional no verificable utilizada como argumento de autoridad.",
                evidencia="Carencia de autores, metodología, revista indexada o enlace contrastable a la fuente primaria.",
                fuentes=["Estándares Internacionales de Divulgación e Integridad Académica"],
                sugerencia="Proporcione la referencia bibliográfica completa (autores, año, revista indexada y DOI) para permitir la verificación independiente de las conclusiones citadas."
            )
        )
        return tuple(hallazgos)

    # 2. Afirmaciones extraordinarias sobre neurobiología, salud o facultades humanas sin respaldo
    patrones_extraordinarios = (
        r"\bel\s+cerebro\s+pierde\s+(completamente|totalmente)\s+su\s+capacidad\s+de\s+adaptaci[oó]n\b",
        r"\bdespu[eé]s\s+de\s+los\s+\d+\s+a[ñn]os\s+el\s+cerebro\s+pierde\b",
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
                    explicacion="Se formula una aseveración biológica, médica o cognitiva extraordinaria que contradice el consenso científico establecido (en neurociencia, la neuroplasticidad y la capacidad de aprendizaje persisten a lo largo de la vida adulta).",
                    motivo="Principio de Sagan: 'Afirmaciones extraordinarias requieren evidencias extraordinarias'.",
                    evidencia="La literatura neurológica y médica internacional desmiente la pérdida total de adaptación cerebral en el envejecimiento saludable.",
                    fuentes=["Organización Mundial de la Salud (OMS)", "Consenso Internacional en Neurociencia y Envejecimiento"],
                    sugerencia="Fundamente la afirmación con investigaciones biomédicas contrastables y evite declaraciones absolutas sobre deterioro biológico irreversible."
                )
            )
            return tuple(hallazgos)

    # 3. Apelación a autoridad anónima o consenso no especificado sin cita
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

    # 4. Fragmentos que requieren contexto imprescindible (métricas o porcentajes huérfanos)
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
