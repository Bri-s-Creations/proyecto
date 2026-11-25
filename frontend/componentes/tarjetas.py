"""
Componente Nativo de Tarjetas y Semáforo Visual para TrueShield.

Emplea componentes nativos de Streamlit: st.container(border=True), st.metric,
st.expander, st.success, st.warning y st.error.
"""

from typing import Any, Dict, List
import streamlit as st


def render_semaforo_visual(semaforo: str, resumen: str, explicacion: str) -> None:
    """Renderiza el dictamen del semáforo con componentes nativos de Streamlit."""
    semaforo_normalizado = str(semaforo).lower()

    with st.container(border=True):
        if semaforo_normalizado == "verde":
            st.success("### 🟢 Semáforo Verde: Evaluación Favorable")
            st.write(f"**Diagnóstico:** {resumen}")
            st.caption(f"**Criterio del Semáforo:** {explicacion}")
        elif semaforo_normalizado == "amarillo":
            st.warning("### 🟡 Semáforo Amarillo: Requiere Revisión o Evidencia")
            st.write(f"**Diagnóstico:** {resumen}")
            st.caption(f"**Criterio del Semáforo:** {explicacion}")
        else:
            st.error("### 🔴 Semáforo Rojo: Inconsistencias o Sesgos Críticos Detectados")
            st.write(f"**Diagnóstico:** {resumen}")
            st.caption(f"**Criterio del Semáforo:** {explicacion}")


def render_metricas_resumen(metricas: Dict[str, Any]) -> None:
    """Renderiza las métricas cuantitativas clave mediante st.metric nativo."""
    col1, col2, col3, col4 = st.columns(4)

    total_obs = metricas.get("total_observaciones", 0)
    rojas = metricas.get("total_alertas_rojas", 0)
    amarillas = metricas.get("total_alertas_amarillas", 0)
    respaldadas = metricas.get("total_respaldadas", 0)

    with col1:
        st.metric(label="Total de Observaciones", value=total_obs)
    with col2:
        st.metric(label="Alertas Críticas (Rojas)", value=rojas)
    with col3:
        st.metric(label="Alertas de Revisión (Amarillas)", value=amarillas)
    with col4:
        st.metric(label="Información Respaldada", value=respaldadas)


def render_detalle_observacion(obs: Dict[str, Any], indice: int) -> None:
    """Renderiza una tarjeta nativa expandible con el detalle completo de un hallazgo."""
    tipo = obs.get("tipo", "Observación")
    severidad = obs.get("nivel_severidad", "Informativa")
    fragmento = obs.get("fragmento", "")
    explicacion = obs.get("explicacion", "")
    motivo = obs.get("motivo", "")
    evidencia = obs.get("evidencia", "")
    fuentes = obs.get("fuentes", [])
    sugerencia = obs.get("sugerencia", "")

    # Icono nativo representativo
    icono = "ℹ️"
    if severidad in ("Alta", "Crítica"):
        icono = "🚨"
    elif severidad == "Media":
        icono = "⚠️"
    elif tipo == "Información Respaldada":
        icono = "✅"

    titulo_expander = f"{icono} Observación #{indice + 1}: {tipo} (Severidad: {severidad})"

    with st.expander(titulo_expander, expanded=(severidad in ("Alta", "Crítica"))):
        with st.container(border=True):
            st.markdown(f"**Fragmento Señalado:**\n> *\"{fragmento}\"*")

            st.write(f"**Explicación:** {explicacion}")
            st.write(f"**Motivo de la Clasificación:** {motivo}")

            if evidencia:
                st.info(f"**Evidencia / Dato Contrastado:**\n{evidencia}")

            if fuentes:
                st.caption(f"**Fuentes Oficiales o Científicas Consultadas:** {', '.join(fuentes)}")

            if sugerencia:
                st.success(f"**Recomendación de Corrección:** {sugerencia}")


def render_lista_recomendaciones(recomendaciones: List[str]) -> None:
    """Renderiza las recomendaciones generales con formato nativo."""
    with st.container(border=True):
        st.subheader("💡 Recomendaciones para Mejorar el Texto")
        for rec in recomendaciones:
            st.markdown(f"- {rec}")
