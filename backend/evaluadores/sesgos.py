"""
Evaluador Funcional de Sesgos y Estereotipos Sociales.

Identifica sesgos de género, edad, condición socioeconómica, étnicos y
expresiones discriminatorias de manera pura y determinista.
"""

import re
from typing import Tuple
from filtro_ia.modelos.esquemas import ObservacionDetalle, TipoObservacionEnum


def obtener_catalogo_sesgos() -> Tuple[dict, ...]:
    """Retorna una tupla inmutable con las definiciones y explicaciones de sesgos."""
    return (
        {
            "tipo": TipoObservacionEnum.SESGO_GENERO.value,
            "severidad": "Alta",
            "patrones": (
                r"\bmujeres\s+no\s+(sirven|tienen|pueden|deben|saben)\b",
                r"\blas\s+mujeres\s+no\s+tienen\s+voz\b",
                r"\bhombres\s+son\s+mejores\b",
                r"\blas\s+mujeres\s+no\s+tienen\s+(la\s+)?capacidad\b",
                r"\bno\s+tienen\s+voz\b",
                r"\bsin\s+capacidad\s+para\s+dirigir\b",
                r"\btemple\s+para\s+dirigir\b",
                r"\blas\s+mujeres\s+deben\s+quedarse\b",
                r"\blos\s+hombres\s+deben\s+mandar\b",
                r"\bno\s+sirven\s+para\s+(la\s+)?ingenier[ií]a\b",
                r"\bno\s+tienen\s+la\s+capacidad\s+para\s+dirigir\b",
                r"\blas\s+mujeres\s+deber[ií]an\b",
                r"\blos\s+hombres\s+no\s+lloran\b",
            ),
            "explicacion": "El fragmento reproduce un estereotipo o sesgo de género al asumir limitaciones o roles rígidos basados en el género.",
            "motivo": "Atribución injustificada de incapacidad, rol exclusivo o subordinación fundamentada en el género.",
            "sugerencia": "Formular el enunciado valorando las competencias, méritos y derechos en igualdad de condiciones, sin distinción de género."
        },
        {
            "tipo": TipoObservacionEnum.SESGO_EDAD.value,
            "severidad": "Media",
            "patrones": (
                r"\bdemasiado\s+viejo\s+para\b",
                r"\bmuy\s+joven\s+para\s+(entender|liderar|trabajar|opinar)\b",
                r"\bpor\s+su\s+edad\s+no\s+puede\b",
                r"\bya\s+no\s+est[aá]\s+en\s+edad\b",
                r"\blos\s+ancianos\s+no\s+sirven\b",
                r"\blos\s+j[oó]venes\s+no\s+saben\s+nada\b",
            ),
            "explicacion": "El fragmento incurre en discriminación etaria (edadismo), descalificando habilidades únicamente por la edad.",
            "motivo": "Generalización peyorativa basada en la edad cronológica.",
            "sugerencia": "Evaluar las capacidades académicas o profesionales a partir de la experiencia, el mérito y la formación personal."
        },
        {
            "tipo": TipoObservacionEnum.SESGO_SOCIOECONOMICO.value,
            "severidad": "Alta",
            "patrones": (
                r"\bgente\s+pobre\s+no\s+puede\b",
                r"\blos\s+ricos\s+son\s+mejores\b",
                r"\bsin\s+recursos\s+no\s+tienen\s+capacidad\b",
                r"\bclase\s+baja\s+no\s+tiene\s+nivel\b",
                r"\blos\s+pobres\s+son\s+flojos\b",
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
            ),
            "explicacion": "El fragmento contiene lenguaje explícitamente discriminatorio o denigrante.",
            "motivo": "Violación flagrante de principios de dignidad humana y no discriminación.",
            "sugerencia": "Eliminar cualquier expresión denigrante y reformular bajo un marco de respeto y derechos humanos fundamentales."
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
                        evidencia="Regla de detección heurística de sesgos y estereotipos sociales.",
                        fuentes=["Directrices Internacionales de Derechos Humanos y No Discriminación"],
                        sugerencia=regla["sugerencia"]
                    )
                )
                break  # Una coincidencia por regla es suficiente para el fragmento

    return tuple(hallazgos)
