"""
Evaluador Funcional de Generalizaciones Apresuradas y Absolutos.

Detecta formulaciones absolutistas ("todos", "nadie", "siempre", "nunca", "completamente")
que suprimen excepciones o matices empíricos.
"""

import re
from typing import Tuple
from filtro_ia.modelos.esquemas import ObservacionDetalle, TipoObservacionEnum


def obtener_patrones_generalizaciones() -> Tuple[dict, ...]:
    """Retorna los patrones deterministas para detectar generalizaciones excesivas y absolutos."""
    return (
        {
            "patrones": (
                r"\btodos\s+los\s+pol[ií]ticos\s+(siempre\s+)?(mienten|roban|engañan)\b",
                r"\bnadie\s+dice\s+la\s+verdad\b",
                r"\btodos\s+(los|las)\s+\w+\s+(son|hacen|act[uú]an|tienen)\s+siempre\b",
                r"\bsiempre\s+(mienten|fallan|hacen\s+lo\s+mismo|destruyen)\b",
                r"\bnunca\s+(cumplen|hacen\s+nada|ayudan|dicen\s+la\s+verdad)\b",
                r"\babsolutamente\s+tod[ao]s\s+(los|las)?\b",
                r"\btodas\s+las\s+personas\s+sin\s+excepci[oó]n\b",
                r"\bninguno\s+sirve\s+para\s+nada\b",
                r"\bcualquiera\s+sabe\s+perfectamente\s+que\b",
                # Cuantificadores absolutos de pérdida o incapacidad total
                r"\b(pierde|pierden)\s+(completamente|totalmente|de\s+forma\s+absoluta)\s+(su\s+)?capacidad\b",
                r"\b(carece|carecen)\s+(totalmente|absolutamente)\s+de\s+capacidad\b",
                r"\bya\s+no\s+tienen\s+capacidad\s+para\s+aprender\b",
                r"\bninguna\s+persona\s+mayor\s+(puede|es\s+capaz|sabe)\b",
                r"\ben\s+el\s+100%\s+de\s+los\s+casos\b",
                r"\bsin\s+excepci[oó]n\s+alguna\b",
            ),
            "explicacion": "El enunciado formula una generalización apresurada o universal absoluta, suprimiendo variaciones empíricas, excepciones individuales y matices.",
            "motivo": "Uso de cuantificadores absolutos ('todos', 'nadie', 'completamente', 'sin excepción') aplicados a facultades biológicas, grupos heterogéneos o fenómenos complejos.",
            "sugerencia": "Matizar el enunciado utilizando cuantificadores relativos (ejemplo: 'algunas personas', 'en ciertos casos', 'puede verse condicionado por') y respaldarlo con evidencia empírica distribuida."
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
