"""
Servicio Principal de Auditoría y Evaluación Textual de TrueShield.

Implementado bajo el paradigma de Programación Funcional:
- Pipeline puramente declarativo y componible.
- Ausencia de efectos colaterales o variables mutables globales.
- Transparencia referencial en cada paso de evaluación.
- Clasificación determinista del semáforo con Structural Pattern Matching.
"""

from functools import reduce
from typing import Any, Dict, List, Set, Tuple

from filtro_ia.modelos.esquemas import (
    ObservacionDetalle,
    RespuestaAuditoria,
    ResumenEvaluacion,
    SemaforoEnum,
    TipoObservacionEnum,
)
from backend.evaluadores.argumentos import evaluar_argumentos_y_coherencia
from backend.evaluadores.evidencia import evaluar_necesidad_evidencia_en_fragmento
from backend.evaluadores.generalizaciones import evaluar_generalizaciones_en_fragmento
from backend.evaluadores.hechos import evaluar_hechos_en_fragmento
from backend.evaluadores.opiniones import evaluar_opiniones_en_fragmento
from backend.evaluadores.segmentador import dividir_en_proposiciones, limpiar_texto
from backend.evaluadores.sesgos import evaluar_sesgos_en_fragmento


def evaluar_proposicion_pura(
    proposicion: str,
    base_hechos: Dict[str, Any]
) -> Tuple[ObservacionDetalle, ...]:
    """
    Evalúa una proposición atómica aplicando todos los evaluadores analíticos puros.
    Composición declarativa de tuplas inmutables.
    """
    return (
        evaluar_hechos_en_fragmento(proposicion, base_hechos)
        + evaluar_sesgos_en_fragmento(proposicion)
        + evaluar_generalizaciones_en_fragmento(proposicion)
        + evaluar_opiniones_en_fragmento(proposicion)
        + evaluar_necesidad_evidencia_en_fragmento(proposicion)
    )


def desduplicar_observaciones(observaciones: Tuple[ObservacionDetalle, ...]) -> Tuple[ObservacionDetalle, ...]:
    """Filtra observaciones idénticas preservando el orden original de manera inmutable."""
    vistos: Set[Tuple[str, str]] = set()
    resultado: List[ObservacionDetalle] = []

    for obs in observaciones:
        clave = (obs.fragmento.strip().lower(), obs.tipo)
        if clave not in vistos:
            vistos.add(clave)
            resultado.append(obs)

    return tuple(resultado)


def calcular_metricas(observaciones: Tuple[ObservacionDetalle, ...]) -> ResumenEvaluacion:
    """Calcula las métricas de la auditoría de forma declarativa."""
    total_rojas = sum(
        1 for obs in observaciones
        if obs.nivel_severidad in ("Alta", "Crítica")
        and obs.tipo != TipoObservacionEnum.INFORMACION_RESPALDADA.value
    )
    total_amarillas = sum(
        1 for obs in observaciones
        if obs.nivel_severidad in ("Media", "Baja")
        and obs.tipo != TipoObservacionEnum.INFORMACION_RESPALDADA.value
    )
    total_respaldadas = sum(
        1 for obs in observaciones
        if obs.tipo == TipoObservacionEnum.INFORMACION_RESPALDADA.value
    )

    # Conteo por categorías analíticas solicitadas para la interfaz
    total_sesgos = sum(
        1 for obs in observaciones
        if any(term in obs.tipo for term in ("Sesgo", "Discriminatoria", "Generalización", "Estereotipo"))
    )
    total_dudosas = sum(
        1 for obs in observaciones
        if any(term in obs.tipo for term in ("Evidencia", "Contexto", "Opinión"))
    )
    total_razonamiento = sum(
        1 for obs in observaciones
        if any(term in obs.tipo for term in ("Contradicción", "Falacia"))
    )
    fuentes_unicas = {
        f for obs in observaciones for f in obs.fuentes if f
    }

    return ResumenEvaluacion(
        total_observaciones=len(observaciones),
        total_alertas_rojas=total_rojas,
        total_alertas_amarillas=total_amarillas,
        total_respaldadas=total_respaldadas,
        total_sesgos=total_sesgos,
        total_dudosas=total_dudosas,
        total_razonamiento=total_razonamiento,
        total_fuentes=len(fuentes_unicas)
    )


def determinar_semaforo(metricas: ResumenEvaluacion) -> Tuple[SemaforoEnum, str, str]:
    """
    Determina de manera pura el estado del semáforo y las explicaciones correspondientes
    mediante coincidencia de patrones (Structural Pattern Matching).
    """
    match (metricas.total_alertas_rojas, metricas.total_alertas_amarillas, metricas.total_respaldadas):
        case (rojas, _, _) if rojas > 0:
            return (
                SemaforoEnum.ROJO,
                "Se han identificado inconsistencias críticas, contradicciones fácticas o sesgos severos en el contenido evaluado.",
                "Rojo: se encontraron contradicciones importantes, desinformación comprobada o sesgos que necesitan atención urgente."
            )
        case (0, amarillas, _) if amarillas > 0:
            return (
                SemaforoEnum.AMARILLO,
                "El texto presenta afirmaciones que requieren evidencia de respaldo, contexto específico, generalizaciones apresuradas o valoraciones subjetivas.",
                "Amarillo: hay afirmaciones que requieren contexto, evidencia adicional, matices o revisión epistemológica."
            )
        case (0, 0, respaldadas) if respaldadas > 0:
            return (
                SemaforoEnum.VERDE,
                "El texto contiene afirmaciones respaldadas por fuentes oficiales o científicas y no presenta sesgos ni inconsistencias fácticas.",
                "Verde: afirmaciones verificadas favorablemente con los datos disponibles; no se detectaron anomalías."
            )
        case _:
            return (
                SemaforoEnum.VERDE,
                "No se encontraron problemas relevantes ni sesgos con los métodos y bases analíticas disponibles.",
                "Verde: no se detectaron sesgos ni inconsistencias en los registros consultados. (Nota: esto no certifica científicamente la veracidad absoluta del texto no cubierto por los datos disponibles)."
            )


def generar_recomendaciones(
    observaciones: Tuple[ObservacionDetalle, ...],
    semaforo: SemaforoEnum
) -> List[str]:
    """Genera recomendaciones accionables y específicas en función de los tipos de hallazgos."""
    tipos_detectados = {obs.tipo for obs in observaciones}
    recomendaciones: List[str] = []

    if TipoObservacionEnum.CONTRADICCION_FACTICA.value in tipos_detectados:
        recomendaciones.append("Sustituya las aserciones incompatibles por datos oficiales fidedignos (consulte el detalle de evidencias).")

    if TipoObservacionEnum.CONTRADICCION_INTERNA.value in tipos_detectados:
        recomendaciones.append("Resuelva las incongruencias lógicas internas asegurando que las premisas no se contrapongan entre sí.")

    if any(t in tipos_detectados for t in (TipoObservacionEnum.SESGO_GENERO.value, TipoObservacionEnum.SESGO_EDAD.value, TipoObservacionEnum.SESGO_SOCIOECONOMICO.value, TipoObservacionEnum.DISCRIMINACION.value)):
        recomendaciones.append("Reformule el lenguaje para erradicar estereotipos, garantizando una perspectiva basada en la equidad y el mérito individual.")

    if TipoObservacionEnum.GENERALIZACION.value in tipos_detectados:
        recomendaciones.append("Sustituya términos absolutistas ('todos', 'nadie', 'siempre') por expresiones matizadas ('en algunos casos', 'con frecuencia').")

    if TipoObservacionEnum.FALACIA.value in tipos_detectados:
        recomendaciones.append("Concentre la argumentación en pruebas lógicas y hechos empíricos, eliminando ataques personales o falsas dicotomías.")

    if TipoObservacionEnum.REQUIERE_EVIDENCIA.value in tipos_detectados:
        recomendaciones.append("Proporcione citas explícitas (autor, estudio, año, metodología) para respaldar las afirmaciones sustantivas.")

    if TipoObservacionEnum.REQUIERE_CONTEXTO.value in tipos_detectados:
        recomendaciones.append("Defina claramente la población, el indicador base y el período temporal de los datos estadísticos citados.")

    if TipoObservacionEnum.OPINION_PERSONAL.value in tipos_detectados:
        recomendaciones.append("Si el objetivo es informativo o técnico, delimite claramente cuándo se trata de una apreciación subjetiva y aporte criterios objetivos.")

    if not recomendaciones:
        recomendaciones.append("El texto analizado mantiene coherencia discursiva y neutralidad según los criterios de auditoría de TrueShield.")

    return recomendaciones


def construir_propuesta_correccion(
    texto_original: str,
    observaciones: Tuple[ObservacionDetalle, ...]
) -> str:
    """Construye una versión sugerida o notas correctivas plegando las sugerencias."""
    sugerencias = [
        f"• {obs.fragmento[:50]}... -> {obs.sugerencia}"
        for obs in observaciones
        if obs.sugerencia and obs.tipo != TipoObservacionEnum.INFORMACION_RESPALDADA.value
    ]

    if not sugerencias:
        return texto_original

    return f"Sugerencias de mejora para el texto:\n" + "\n".join(sugerencias)


def auditar_texto(
    texto: str,
    base_hechos: Dict[str, Any]
) -> RespuestaAuditoria:
    """
    Función orquestadora puramente funcional:
    Recibe el texto y la base de conocimiento, ejecuta el pipeline analítico
    y devuelve la respuesta tipada inmutable.
    """
    texto_limpio = limpiar_texto(texto)
    if not texto_limpio:
        return RespuestaAuditoria(
            semaforo=SemaforoEnum.AMARILLO,
            resumen_general="El texto proporcionado está vacío o no contiene proposiciones analizables.",
            explicacion_semaforo="Amarillo: entrada vacía o insuficiente.",
            observaciones=[],
            recomendaciones=["Por favor ingrese un texto con contenido analizable."],
            texto_original=texto,
            texto_propuesto="",
            resumen_metricas=ResumenEvaluacion()
        )

    proposiciones = dividir_en_proposiciones(texto_limpio)

    # 1. Aplicación de evaluadores sobre cada proposición (map funcional)
    observaciones_proposiciones: Tuple[ObservacionDetalle, ...] = tuple(
        hallazgo
        for prop in proposiciones
        for hallazgo in evaluar_proposicion_pura(prop, base_hechos)
    )

    # 2. Evaluación global de argumentos y coherencia
    observaciones_globales = evaluar_argumentos_y_coherencia(proposiciones, texto_limpio)

    # 3. Agrupación y desduplicación
    todas_observaciones = desduplicar_observaciones(observaciones_proposiciones + observaciones_globales)

    # 4. Cálculo de métricas
    metricas = calcular_metricas(todas_observaciones)

    # 5. Determinación del semáforo con pattern matching
    semaforo, resumen, explicacion = determinar_semaforo(metricas)

    # 6. Recomendaciones declarativas
    recomendaciones = generar_recomendaciones(todas_observaciones, semaforo)

    # 7. Propuesta de texto
    texto_propuesto = construir_propuesta_correccion(texto_limpio, todas_observaciones)

    return RespuestaAuditoria(
        semaforo=semaforo,
        resumen_general=resumen,
        explicacion_semaforo=explicacion,
        observaciones=list(todas_observaciones),
        recomendaciones=recomendaciones,
        texto_original=texto_limpio,
        texto_propuesto=texto_propuesto,
        resumen_metricas=metricas
    )
