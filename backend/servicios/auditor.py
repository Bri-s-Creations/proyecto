"""
Servicio Principal de Auditoría y Evaluación Textual de TrueShield.

Implementado bajo el paradigma de Programación Funcional:
- Pipeline puramente declarativo y componible.
- Ausencia de efectos colaterales o variables mutables globales.
- Transparencia referencial en cada paso de evaluación.
- Clasificación determinista del semáforo con Structural Pattern Matching.
- Sustitución textual basada estrictamente en evidencia demostrada (evitando invenciones).
- Distinción epistémica: la falta de evidencia no se declara automáticamente como alucinación de IA.
"""

from functools import reduce
import re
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


def _aplicar_sustitucion_factica_individual(texto_acumulado: str, obs: ObservacionDetalle) -> str:
    """
    Función pura auxiliar para functools.reduce:
    Aplica una sustitución textual únicamente cuando existe evidencia fáctica verificada
    y suficiente para justificar el reemplazo sin incurrir en invenciones.
    """
    frag_lower = obs.fragmento.lower()

    # 1. Caso Director FIME atribuido erróneamente a exdirector
    if "víctor castillo" in frag_lower or "victor castillo" in frag_lower:
        patron = re.compile(r"\bVíctor\s+Castillo\b", re.IGNORECASE)
        if patron.search(texto_acumulado):
            texto_acumulado = patron.sub("Dr. Walter Alexander Mata López", texto_acumulado)

    # 2. Caso Carreras FIME: atribución indebida de Medicina
    if "medicina" in frag_lower and ("fime" in frag_lower or "facultad de ingeniería mecánica" in frag_lower):
        patron_medicina = re.compile(r"la\s+carrera\s+de\s+Medicina\s+se\s+imparte\s+en\s+la\s+FIME", re.IGNORECASE)
        if patron_medicina.search(texto_acumulado):
            texto_acumulado = patron_medicina.sub(
                "la carrera de Medicina no pertenece a la FIME (las carreras oficiales de la FIME son ICI, IME, Mecatrónica e ISET)",
                texto_acumulado
            )

    # 3. Caso Exrectores UdeC atribuidos como rector actual
    for exrector in ("José Eduardo Hernández Nava", "Ramón Arturo Cedillo Nakay", "Miguel Ángel Aguayo López"):
        patron_ex = re.compile(re.escape(exrector), re.IGNORECASE)
        if patron_ex.search(texto_acumulado) and "rector" in frag_lower:
            texto_acumulado = patron_ex.sub("Dr. Christian Jorge Torres Ortiz Zermeño", texto_acumulado)

    # 4. Caso curas milagrosas desmentidas por consenso médico
    patron_cancer = re.compile(r"consumir\s+jugo\s+de\s+limón\s+cura\s+el\s+cáncer\s+en\s+tres\s+días", re.IGNORECASE)
    if patron_cancer.search(texto_acumulado):
        texto_acumulado = patron_cancer.sub(
            "los tratamientos oncológicos requieren intervención médica validada (cirugía, quimioterapia, radioterapia o inmunoterapia)",
            texto_acumulado
        )

    return texto_acumulado


def construir_propuesta_correccion(
    texto_original: str,
    observaciones: Tuple[ObservacionDetalle, ...]
) -> str:
    """
    Construye la propuesta de texto corregido bajo principios de rigor epistémico:
    1. Si existe EVIDENCIA SUFICIENTE (contradicción fáctica comprobada), se realiza la sustitución textual precisa.
    2. Si NO hay evidencia suficiente para sustituir (afirmaciones sin evidencia, falta de contexto, generalizaciones),
       NO se inventa un reemplazo arbitrario ni se tilda de alucinación; en su lugar, se explica claramente
       qué información o fuentes necesitan verificarse.
    """
    # Filtrar observaciones de contradicción fáctica que cuenten con evidencia contrastada
    obs_con_evidencia = tuple(
        obs for obs in observaciones
        if obs.tipo == TipoObservacionEnum.CONTRADICCION_FACTICA.value
    )

    # Reducción funcional para sustitución fáctica directa
    texto_sustituido = reduce(_aplicar_sustitucion_factica_individual, obs_con_evidencia, texto_original)
    hubo_sustitucion = (texto_sustituido != texto_original)

    # Identificar observaciones que carecen de evidencia suficiente para sustitución automática
    obs_para_verificar = [
        obs for obs in observaciones
        if obs.tipo in (
            TipoObservacionEnum.REQUIERE_EVIDENCIA.value,
            TipoObservacionEnum.REQUIERE_CONTEXTO.value,
            TipoObservacionEnum.GENERALIZACION.value,
            TipoObservacionEnum.CONTRADICCION_INTERNA.value,
            TipoObservacionEnum.SESGO_GENERO.value,
            TipoObservacionEnum.SESGO_EDAD.value,
            TipoObservacionEnum.SESGO_SOCIOECONOMICO.value,
<<<<<<< HEAD
            TipoObservacionEnum.DISCRIMINACION.value,
            TipoObservacionEnum.FALACIA.value,
=======
>>>>>>> 31962c12f671ad6322d04b65a940a5d16d7e10f4
        )
    ]

    puntos_verificacion = []
    for obs in obs_para_verificar:
        frag = obs.fragmento[:60] + ("..." if len(obs.fragmento) > 60 else "")
        if obs.tipo == TipoObservacionEnum.REQUIERE_EVIDENCIA.value:
            puntos_verificacion.append(
                f"• «{frag}»: Carece de citas o referencias específicas. Requiere contrastar con estudios directos antes de poder sustituirla o validarla (la ausencia de evidencia no implica falsedad automática)."
            )
        elif obs.tipo == TipoObservacionEnum.REQUIERE_CONTEXTO.value:
            puntos_verificacion.append(
                f"• «{frag}»: Requiere especificar el período temporal, la población objetivo o la línea base de comparación."
            )
        elif obs.tipo == TipoObservacionEnum.GENERALIZACION.value:
            puntos_verificacion.append(
<<<<<<< HEAD
                f"• «{frag}»: Requiere matizar términos absolutos ('todos', 'nadie', 'siempre', 'completamente') con datos de distribución empírica."
=======
                f"• «{frag}»: Requiere matizar términos absolutos ('todos', 'nadie', 'siempre') con datos de distribución empírica."
>>>>>>> 31962c12f671ad6322d04b65a940a5d16d7e10f4
            )
        elif obs.tipo == TipoObservacionEnum.CONTRADICCION_INTERNA.value:
            puntos_verificacion.append(
                f"• «{frag}»: Presenta premisas opuestas entre sí dentro del mismo texto; requiere armonizar las premisas lógicas."
            )
<<<<<<< HEAD
        elif obs.tipo == TipoObservacionEnum.FALACIA.value:
            puntos_verificacion.append(
                f"• «{frag}»: Presenta un salto inferencial o falacia; requiere fundamentar la conclusión con premisas demostradas y pertinentes."
            )
        elif obs.tipo == TipoObservacionEnum.DISCRIMINACION.value:
            puntos_verificacion.append(
                f"• «{frag}»: Contiene llamados de exclusión o trato discriminatorio; requiere reformulación bajo el principio de igualdad de derechos y mérito individual."
            )
=======
>>>>>>> 31962c12f671ad6322d04b65a940a5d16d7e10f4
        elif "Sesgo" in obs.tipo:
            puntos_verificacion.append(
                f"• «{frag}»: Contiene formulaciones estereotipadas; requiere reformulación con base en competencias y criterios objetivos."
            )

<<<<<<< HEAD
    # Eliminar duplicados preservando orden
    puntos_verificacion = list(dict.fromkeys(puntos_verificacion))

=======
>>>>>>> 31962c12f671ad6322d04b65a940a5d16d7e10f4
    # Composición final de la propuesta
    if hubo_sustitucion and puntos_verificacion:
        return (
            f"Texto corregido con base en evidencia disponible:\n"
            f"{texto_sustituido}\n\n"
            f"Aspectos adicionales que requieren verificación independiente:\n"
            + "\n".join(puntos_verificacion)
        )
    elif hubo_sustitucion:
        return texto_sustituido
    elif puntos_verificacion:
        return (
            f"Texto original:\n"
            f"{texto_original}\n\n"
            f"Aspectos que requieren verificación (no hay evidencia suficiente para una sustitución automática):\n"
            + "\n".join(puntos_verificacion)
        )

    return texto_original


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

    # 7. Propuesta de texto corregido / puntos que requieren verificación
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
