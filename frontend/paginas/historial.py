"""
Página de Historial de Auditorías de TrueShield.
"""

from typing import Any, Dict, List
import streamlit as st


def render_pagina_historial() -> None:
    """Permite consultar y gestionar el historial de auditorías de la sesión en curso."""
    st.title("📜 Historial de análisis")
    st.caption("Registro de textos evaluados durante la sesión actual de trabajo.")

    historial: List[Dict[str, Any]] = st.session_state.get("historial_auditorias", [])

    if not historial:
        with st.container(border=True):
            st.info("El historial de análisis se encuentra vacío.")
            st.write("Las auditorías que realice durante esta sesión quedarán registradas aquí para su consulta.")
            if st.button("Realizar una auditoría ➡️", type="primary"):
                st.session_state["seccion_activa"] = "Analizar texto"
                st.rerun()
        return

    col_total, col_limpiar = st.columns([3, 1])
    with col_total:
        st.write(f"**Total de análisis registrados:** {len(historial)}")
    with col_limpiar:
        if st.button("🧹 Limpiar historial", use_container_width=True, type="secondary"):
            st.session_state["historial_auditorias"] = []
            st.session_state["ultimo_resultado"] = None
            st.success("Historial reiniciado correctamente.")
            st.rerun()

    st.divider()

    for i, registro in enumerate(historial):
        semaforo = registro.get("semaforo", "verde")
        icono = "🟢" if semaforo == "verde" else "🟡" if semaforo == "amarillo" else "🔴"
        fecha = registro.get("fecha_hora", "")
        texto = registro.get("texto", "")
        resumen = registro.get("resumen", "")
        obs_total = registro.get("total_observaciones", 0)

        titulo_tarjeta = f"{icono} Auditoría #{len(historial) - i}: {fecha} — {obs_total} hallazgo(s)"

        with st.expander(titulo_tarjeta, expanded=(i == 0)):
            with st.container(border=True):
                st.markdown(f"**Texto evaluado:**\n> *\"{texto}\"*")
                st.write(f"**Diagnóstico:** {resumen}")
                st.caption(f"Semáforo emitido: **{semaforo.upper()}**")

                if st.button(f"Cargar en resultados detallados #{len(historial) - i}", key=f"btn_cargar_hist_{i}"):
                    st.session_state["ultimo_resultado"] = registro.get("resultado_completo", {})
                    st.session_state["seccion_activa"] = "Resultados del análisis"
                    st.rerun()
