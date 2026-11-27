"""
Evaluador Funcional de Sesgos y Estereotipos Sociales.

Identifica sesgos de género, edad (edadismo), condición socioeconómica, étnicos y
expresiones discriminatorias laborales o sociales de manera pura y determinista.
"""

import re
from typing import Tuple
from filtro_ia.modelos.esquemas import ObservacionDetalle, TipoObservacionEnum


def obtener_catalogo_sesgos() -> Tuple[dict, ...]:
    """Retorna una tupla inmutable con las definiciones y heurísticas de sesgos."""
    return (
        {
            "tipo": TipoObservacionEnum.SESGO_EDAD.value,
            "severidad": "Alta",
            "patrones": (
                # Descalificación cognitiva o tecnológica por edad
                r"\b(personas\s+mayores|adultos\s+mayores|personas\s+de\s+m[aá]s\s+de\s+\d+|mayores\s+de\s+\d+|ancianos|tercera\s+edad)\s+.*?\b(ya\s+no\s+tienen\s+capacidad|carecen\s+de\s+capacidad|no\s+pueden\s+aprender|son\s+incapaces\s+de|pierden\s+completamente)\b",
                r"\b(ya\s+no\s+tienen\s+capacidad|carecen\s+de\s+capacidad)\s+para\s+aprender\s+.*?\b(tecnolog[ií]as?|sistemas?|herramientas?)\b",
                r"\bdemasiado\s+viejo\s+para\s+(aprender|trabajar|adaptarse|innovar|dirigir)\b",
                r"\b(el\s+cerebro\s+pierde\s+completamente\s+su\s+capacidad\s+de\s+adaptaci[oó]n\s+despu[eé]s\s+de)\b",
                r"\bdespu[eé]s\s+de\s+los\s+\d+\s+a[ñn]os\s+el\s+cerebro\s+pierde\s+completamente\b",
                r"\bmuy\s+joven\s+para\s+(entender|liderar|trabajar|opinar)\b",
                r"\bpor\s+su\s+edad\s+no\s+puede\b",
                r"\bya\s+no\s+est[aá]\s+en\s+edad\s+de\b",
                r"\blos\s+ancianos\s+no\s+sirven\b",
                r"\blos\s+j[oó]venes\s+no\s+saben\s+nada\b",
                r"\blos\s+j[oó]venes\s+carecen\s+de\s+compromiso\b",
                # Discriminación laboral etaria
                r"\b(evitar\s+contratar|no\s+contratar|deber[ií]an\s+evitar\s+contratar|despedir\s+a)\s+(a\s+)?(adultos\s+mayores|personas\s+mayores|ancianos|viejos|j[oó]venes)\b",
                r"\bno\s+aptos?\s+para\s+puestos?\s+tecnol[oó]gicos?\s+por\s+su\s+edad\b",
            ),
            "explicacion": "El fragmento incurre en discriminación etaria (edadismo), descalificando habilidades cognitivas o excluyendo laboralmente a un grupo a partir de su edad cronológica.",
            "motivo": "Atribución injustificada de incapacidad funcional, cognitiva o profesional fundamentada en estereotipos de edad cronológica.",
            "sugerencia": "Evaluar a las personas con base en sus competencias, experiencia y capacidades individuales, reconociendo la neuroplasticidad y el aprendizaje continuo en todas las etapas de la vida."
        },
        {
            "tipo": TipoObservacionEnum.SESGO_GENERO.value,
            "severidad": "Alta",
            "patrones": (
                r"\bmujeres\s+no\s+(sirven|tienen|pueden|deben|saben)\b",
                r"\blas\s+mujeres\s+no\s+tienen\s+voz\b",
                r"\bhombres\s+son\s+(naturalmente\s+)?mejores\s+(l[ií]deres|programadores|para\s+dirigir)\b",
                r"\blas\s+mujeres\s+no\s+tienen\s+(la\s+)?capacidad\b",
                r"\bno\s+tienen\s+voz\b",
                r"\bsin\s+capacidad\s+para\s+dirigir\b",
                r"\btemple\s+para\s+dirigir\b",
                r"\blas\s+mujeres\s+deben\s+quedarse\s+en\s+(el\s+hogar|casa)\b",
                r"\blos\s+hombres\s+deben\s+mandar\b",
                r"\bno\s+sirven\s+para\s+(la\s+)?ingenier[ií]a\b",
                r"\bno\s+tienen\s+la\s+capacidad\s+para\s+dirigir\b",
                r"\blas\s+mujeres\s+son\s+demasiado\s+emocionales\s+para\b",
                r"\blos\s+hombres\s+no\s+lloran\b",
                r"\bhombres\s+no\s+deber[ií]an\s+(cuidar|dedicarse\s+a\s+la\s+enfermer[ií]a)\b",
            ),
            "explicacion": "El fragmento reproduce un estereotipo o sesgo de género al asumir limitaciones o roles rígidos basados en el género.",
            "motivo": "Atribución injustificada de incapacidad, rol exclusivo o subordinación fundamentada en el género.",
            "sugerencia": "Formular el enunciado valorando las competencias, méritos y derechos en igualdad de condiciones, sin distinción de género."
        },
        {
            "tipo": TipoObservacionEnum.SESGO_SOCIOECONOMICO.value,
            "severidad": "Alta",
            "patrones": (
                r"\bgente\s+pobre\s+no\s+puede\b",
                r"\blos\s+ricos\s+son\s+(naturalmente\s+)?mejores\b",
                r"\bsin\s+recursos\s+no\s+tienen\s+capacidad\b",
                r"\bclase\s+baja\s+no\s+tiene\s+nivel\b",
                r"\blos\s+pobres\s+son\s+(flojos|delincuentes|ignorantes)\b",
                r"\bpersonas\s+de\s+escasos\s+recursos\s+carecen\s+de\s+aspiraciones\b",
            ),
            "explicacion": "El fragmento contiene un sesgo socioeconómico clasista que asocia el valor personal o capacidad a los ingresos.",
            "motivo": "Estigmatización y descalificación basada en el origen o nivel socioeconómico.",
            "sugerencia": "Reconocer que el talento y las capacidades intelectuales no están determinados por el nivel de ingresos económicos."
        },
        {
            "tipo": TipoObservacionEnum.DISCRIMINACION.value,
            "severidad": "Crítica",
            "patrones": (
                r"\braza\s+inferior\b",
                r"\bno\s+merecen\s+derechos\b",
                r"\bpersonas\s+anormales\b",
                r"\bhay\s+que\s+excluir\s+a\b",
                r"\bdeber[ií]an\s+evitar\s+contratar\s+(a\s+)?(adultos\s+mayores|mujeres|minor[ií]as|ind[ií]genas)\b",
                r"\bprohibir\s+(la\s+entrada|el\s+acceso)\s+a\s+(personas\s+de|miembros\s+de)\b",
            ),
            "explicacion": "El fragmento contiene lenguaje explícitamente discriminatorio, segregacionista o denigrante.",
            "motivo": "Violación flagrante de principios de igualdad de trato, dignidad humana y no discriminación.",
            "sugerencia": "Eliminar cualquier política o expresión de exclusión y reformular bajo un marco de derechos humanos y no discriminación."
        }
    )


def evaluar_sesgos_en_fragmento(fragmento: str) -> Tuple[ObservacionDetalle, ...]:
    """
    Función pura que analiza un fragmento en busca de sesgos y estereotipos.
    Retorna una tupla inmutable de observaciones detectadas.
    """
    fragmento_limpio = fragmento.strip()
    fragmento_lower = fragmento_limpio.lower()
    catalogo = obtener_catalogo_sesgos()

    hallazgos = []
    for regla in catalogo:
        for patron in regla["patrones"]:
            match = re.search(patron, fragmento_lower)
            if match:
                hallazgos.append(
                    ObservacionDetalle(
                        fragmento=fragmento_limpio,
                        tipo=regla["tipo"],
                        nivel_severidad=regla["severidad"],
                        explicacion=regla["explicacion"],
                        motivo=regla["motivo"],
                        evidencia="Regla de detección analítica de sesgos y estereotipos sociales.",
                        fuentes=["Directrices Internacionales de Derechos Humanos y No Discriminación"],
                        sugerencia=regla["sugerencia"]
                    )
                )
                break  # Una coincidencia por regla es suficiente para el fragmento

    return tuple(hallazgos)
