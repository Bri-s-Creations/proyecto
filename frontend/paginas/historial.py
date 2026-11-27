"""
Página de Historial de Auditorías de TrueShield.
"""

from typing import Any, Dict, List
import streamlit as st


def render_pagina_historial() -> None:
    """Permite consultar de forma visual y rápida las auditorías previas de la sesión."""
    st.markdown("# 📜 Historial de Análisis")
    st.caption("Registro de textos evaluados durante la sesión actual de trabajo.")

    historial: List[Dict[str, Any]] = st.session_state.get("historial_auditorias", [])

    if not historial:
        with st.container(border=True):
            st.info("ℹ️ El historial de análisis se encuentra vacío.")
            st.write("Las auditorías que realice durante la sesión se archivarán aquí para su consulta.")
            if st.button("Realizar una auditoría en el Panel principal ➡️", type="primary"):
                st.session_state["seccion_activa"] = "Panel principal"
                st.rerun()
        return

    c_conteo, c_boton = st.columns([3, 1])
    with c_conteo:
        st.markdown(f"**Total de análisis registrados:** `{len(historial)}`")
    with c_boton:
        if st.button("🧹 Limpiar historial", use_container_width=True):
            st.session_state["historial_auditorias"] = []
            st.session_state["ultimo_resultado"] = None
            st.success("Historial reiniciado correctamente.")
            st.rerun()

    st.divider()

    for i, reg in enumerate(historial):
        semaforo = reg.get("semaforo", "verde")
        icono = "🟢" if semaforo == "verde" else "🟡" if semaforo == "amarillo" else "🔴"
        fecha = reg.get("fecha_hora", "")
        texto = reg.get("texto", "")
        resumen = reg.get("resumen", "")
        total_obs = reg.get("total_observaciones", 0)

        resumen_texto = texto[:70] + ("..." if len(texto) > 70 else "")
        titulo = f"{icono} #{len(historial) - i} | {fecha} | {total_obs} hallazgo(s) — *\"{resumen_texto}\"*"

        with st.expander(titulo, expanded=(i == 0)):
            with st.container(border=True):
                st.markdown(f"**Texto auditado:**\n> *\"{texto}\"*")
                st.write(f"**Diagnóstico:** {resumen}")
                st.markdown(f"**Semáforo:** `{semaforo.upper()}`")

                if st.button(f"🔍 Cargar en panel principal #{len(historial) - i}", key=f"btn_hist_{i}"):
                    st.session_state["ultimo_resultado"] = reg.get("resultado_completo", {})
                    st.session_state["texto_precargado"] = reg.get("texto", "")
                    st.session_state["seccion_activa"] = "Panel principal"
                    st.rerun()
