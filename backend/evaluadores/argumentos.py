"""
Evaluador Funcional de Calidad Argumentativa, Falacias y Coherencia Lógica.

Detecta falacias comunes (ad hominem, falsa dicotomía, pendiente resbaladiza)
y contradicciones lógicas internas dentro del mismo texto.
"""

import re
from typing import Tuple
from filtro_ia.modelos.esquemas import ObservacionDetalle, TipoObservacionEnum


def detectar_falacias(fragmento: str) -> Tuple[ObservacionDetalle, ...]:
    """Detecta falacias argumentativas típicas en el fragmento."""
    fragmento_limpio = fragmento.strip()
    fragmento_lower = fragmento_limpio.lower()
    hallazgos = []

    patrones_falacias = (
        {
            "nombre": "Falacia Ad Hominem",
            "patrones": (
                r"\bno\s+le\s+hagan\s+caso\s+porque\s+(es\s+un|carece\s+de)\b",
                r"\bdescalificable\s+porque\s+su\s+vida\s+privada\b",
                r"\bporque\s+es\s+un\s+(incompetente|mentiroso|ignorante|corrupto)\b",
                r"\bsu\s+aspecto\s+demuestra\s+que\s+no\s+sabe\b",
            ),
            "explicacion": "Se recurre a un ataque personal (Ad Hominem) hacia el emisor o individuo, en lugar de refutar sus argumentos o evidencias.",
            "motivo": "Sustitución de refutación argumentativa por descalificación personal.",
            "sugerencia": "Concentre el análisis en los datos y premisas expuestas, evitando adjetivos o ataques personales."
        },
        {
            "nombre": "Falacia de Falsa Dicotomía",
            "patrones": (
                r"\bo\s+(est[aá]s|est[aá]n)\s+(con\s+nosotros|conmigo)\s+o\s+(est[aá]s|est[aá]n)\s+en\s+contra\b",
                r"\bo\s+se\s+acepta\s+esto\s+o\s+(se\s+destruye|se\s+acaba)\b",
                r"\bo\s+apoyas\s+a\s+\w+\s+o\s+eres\s+enemigo\b",
            ),
            "explicacion": "Se plantea un dilema reduccionista que fuerza a elegir entre dos extremos, ocultando alternativas intermedias válidas.",
            "motivo": "Polarización argumentativa artificial (blanco o negro).",
            "sugerencia": "Reconocer el espectro de posturas intermedias y soluciones no excluyentes."
        },
        {
            "nombre": "Falacia de Pendiente Resbaladiza",
            "patrones": (
                r"\bsi\s+permitimos\s+\w+,?\s+inevitablemente\s+(se\s+destruir[aá]|llevar[aá]\s+al\s+colapso)\b",
                r"\bsi\s+se\s+aprueba\s+\w+,?\s+ser[aá]\s+el\s+fin\s+de\s+toda\b",
            ),
            "explicacion": "Se argumenta que una acción moderada desatará inevitablemente una cadena catastrófica de eventos sin demostrar el nexo causal.",
            "motivo": "Proyección causal fatalista no fundamentada.",
            "sugerencia": "Demuestre con evidencia cada eslabón causal en lugar de asumir desenlaces extremos automáticos."
        }
    )

    for regla in patrones_falacias:
        for patron in regla["patrones"]:
            if re.search(patron, fragmento_lower):
                hallazgos.append(
                    ObservacionDetalle(
                        fragmento=fragmento_limpio,
                        tipo=TipoObservacionEnum.FALACIA.value,
                        nivel_severidad="Media",
                        explicacion=regla["explicacion"],
                        motivo=regla["motivo"],
                        evidencia=f"Detección de esquema argumentativo inválido: {regla['nombre']}.",
                        fuentes=["Teoría de la Argumentación y Falacias Lógicas Formales"],
                        sugerencia=regla["sugerencia"]
                    )
                )
                break

    return tuple(hallazgos)


def detectar_contradicciones_internas(
    proposiciones: Tuple[str, ...],
    texto_completo: str
) -> Tuple[ObservacionDetalle, ...]:
    """
    Función pura que analiza si existen afirmaciones mutuamente excluyentes dentro del texto.
    """
    texto_lower = texto_completo.lower()
    hallazgos = []

    # Pares de afirmaciones opuestas sobre la misma variable o dimensión
    pares_incompatibles = (
        (
            (r"\baument[oó]\s+(significativamente\s+)?(sus\s+)?ganancias\b", r"\bcrecieron\s+los\s+ingresos\b"),
            (r"\bingresos\s+disminuyeron\s+en\s+todos\s+los\s+trimestres\b", r"\bcayeron\s+las\s+ganancias\b", r"\bp[eé]rdidas\s+en\s+todos\b"),
            "Inconsistencia financiera: se afirma simultáneamente un incremento notable en ganancias y una disminución o pérdida constante de ingresos.",
            "Principio de no contradicción: dos proposiciones contrarias no pueden ser verdaderas simultáneamente en el mismo contexto."
        ),
        (
            (r"\bes\s+(completamente\s+)?seguro\b", r"\bno\s+presenta\s+ning[uú]n\s+riesgo\b"),
            (r"\bpresenta\s+riesgos\s+mortales\b", r"\baltamente\s+peligroso\b"),
            "Inconsistencia de seguridad: se declara que un elemento es totalmente seguro mientras a la vez se le atribuyen peligros graves o mortales.",
            "Coexistencia de juicios lógicamente incompatibles sobre el nivel de riesgo."
        ),
        (
            (r"\btodos\s+los\s+participantes\s+aprobaron\b",),
            (r"\bla\s+mayor[ií]a\s+reprob[oó]\b", r"\bhubo\s+muchos\s+reprobados\b"),
            "Inconsistencia cuantitativa: se afirma que la totalidad aprobó pero se sostiene también que la mayoría reprobó.",
            "Incompatibilidad de conjuntos cuantitativos."
        )
    )

    for afirmacion_a, afirmacion_b, explicacion, motivo in pares_incompatibles:
        tiene_a = any(re.search(p, texto_lower) for p in afirmacion_a)
        tiene_b = any(re.search(p, texto_lower) for p in afirmacion_b)

        if tiene_a and tiene_b:
            hallazgos.append(
                ObservacionDetalle(
                    fragmento=texto_completo.strip()[:180] + ("..." if len(texto_completo) > 180 else ""),
                    tipo=TipoObservacionEnum.CONTRADICCION_INTERNA.value,
                    nivel_severidad="Alta",
                    explicacion=explicacion,
                    motivo=motivo,
                    evidencia="Coexistencia en el mismo texto de enunciados mutuamente contradictorios.",
                    fuentes=["Lógica Clásica y Coherencia Proposicional"],
                    sugerencia="Armonice la redacción clarificando las condiciones específicas o elimine la aserción contradictoria."
                )
            )

    return tuple(hallazgos)


def evaluar_argumentos_y_coherencia(
    proposiciones: Tuple[str, ...],
    texto_completo: str
) -> Tuple[ObservacionDetalle, ...]:
    """Orquesta la evaluación argumentativa combinando detección de falacias y contradicciones."""
    hallazgos_falacias = tuple(
        hallazgo
        for prop in proposiciones
        for hallazgo in detectar_falacias(prop)
    )
    hallazgos_contradicciones = detectar_contradicciones_internas(proposiciones, texto_completo)
    return hallazgos_falacias + hallazgos_contradicciones
