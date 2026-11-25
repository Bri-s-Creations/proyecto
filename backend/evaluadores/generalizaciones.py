"""
Evaluador Funcional de Generalizaciones Apresuradas y Absolutos.

Detecta formulaciones absolutistas ("todos", "nadie", "siempre", "nunca")
que suprimen excepciones o matices empíricos.
"""

import re
from typing import Tuple
from filtro_ia.modelos.esquemas import ObservacionDetalle, TipoObservacionEnum


def obtener_patrones_generalizaciones() -> Tuple[dict, ...]:
    """Retorna los patrones deterministas para detectar generalizaciones excesivas."""
    return (
        {
            "patrones": (
                r"\btodos\s+los\s+pol[ií]ticos\s+(siempre\s+)?(mienten|roban|engañan)\b",
                r"\bnadie\s+dice\s+la\s+verdad\b",
                r"\btodos\s+(los|las)\s+\w+\s+(son|hacen|act[uú]an|tienen)\s+siempre\b",
                r"\bsiempre\s+(mienten|fallan|hacen\s+lo\s+mismo|destruyen)\b",
                r"\bnunca\s+(cumplen|hacen\s+nada|ayudan|dicen\s+la\s+verdad)\b",
                r"\babsolutamente\s+todos\s+(los|las)?\b",
                r"\btodas\s+las\s+personas\s+sin\s+excepci[oó]n\b",
                r"\bninguno\s+sirve\s+para\s+nada\b",
                r"\bcualquiera\s+sabe\s+perfectamente\s+que\b",
            ),
            "explicacion": "El enunciado formula una generalización apresurada o universal, ignorando variaciones empíricas y casos particulares.",
            "motivo": "Uso de cuantificadores universales absolutos ('todos', 'nadie', 'siempre', 'nunca') aplicados a grupos heterogéneos o situaciones complejas.",
            "sugerencia": "Matizar el enunciado utilizando cuantificadores relativos (ejemplo: 'algunos', 'en diversas ocasiones', 'un sector de') y respaldarlo con evidencia específica."
        },
    )


def evaluar_generalizaciones_en_fragmento(fragmento: str) -> Tuple[ObservacionDetalle, ...]:
    """
    Función pura que analiza si un fragmento contiene generalizaciones no matizadas.
    """
    fragmento_limpio = fragmento.strip()
    fragmento_lower = fragmento_limpio.lower()
    catalogo = obtener_patrones_generalizaciones()

    hallazgos = []
    for regla in catalogo:
        for patron in regla["patrones"]:
            if re.search(patron, fragmento_lower):
                hallazgos.append(
                    ObservacionDetalle(
                        fragmento=fragmento_limpio,
                        tipo=TipoObservacionEnum.GENERALIZACION.value,
                        nivel_severidad="Media",
                        explicacion=regla["explicacion"],
                        motivo=regla["motivo"],
                        evidencia="Análisis lingüístico-cuantitativo de universalización sin evidencia distributiva.",
                        fuentes=["Principios de Lógica Informal y Pensamiento Crítico"],
                        sugerencia=regla["sugerencia"]
                    )
                )
                break

    return tuple(hallazgos)
