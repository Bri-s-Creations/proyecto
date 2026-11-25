"""
Módulo Segmentador de Texto Funcional.

Divide el texto en proposiciones, oraciones o cláusulas atómicas manteniendo
la inmutabilidad y la pureza funcional.
"""

import re
from typing import Tuple


def limpiar_texto(texto: str) -> str:
    """Normaliza espacios en blanco sin mutar cadenas globales."""
    return " ".join(texto.strip().split())


def dividir_en_proposiciones(texto: str) -> Tuple[str, ...]:
    """
    Segmenta un texto en oraciones y proposiciones relevantes utilizando reglas declarativas.
    Retorna una tupla inmutable de fragmentos con contenido sustantivo.
    """
    if not texto or not texto.strip():
        return ()

    # Separar por signos de puntuación fuerte y saltos de línea
    patron_oraciones = re.compile(r'[^.!?;\n]+[.!?;\n]?')
    coincidencias = patron_oraciones.findall(texto)

    proposiciones = tuple(
        proposicion.strip()
        for c in coincidencias
        for proposicion in [c.strip()]
        if len(proposicion) > 3
    )

    return proposiciones if proposiciones else (texto.strip(),)
