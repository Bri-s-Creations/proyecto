"""
Portada de bienvenida de TrueShield.
Interfaz compacta, tecnológica y adaptable.
"""

import streamlit as st
from frontend.componentes.logo import render_logo


def render_pagina_portada() -> None:
    """Renderiza la portada de bienvenida."""

    col_izq, col_centro, col_der = st.columns([1, 4, 1])

    with col_centro:
        with st.container(border=True):

            # Logotipo centrado
            _, col_logo, _ = st.columns([1, 2, 1])

            with col_logo:
                render_logo(ancho=135)

            # Identidad del proyecto
            _, col_titulo, _ = st.columns([1, 4, 1])

            with col_titulo:
                st.title("TrueShield")
                st.caption("Detector de sesgos y alucinaciones")

            st.markdown(
                "<center>🛡️ <b>Analiza. Cuestiona. Comprueba.</b></center>",
                unsafe_allow_html=True
            )

            st.divider()

            # Bienvenida
            st.markdown("### ¡Hola, bienvenido!")

            st.write(
                "Identifica sesgos, cuestiona afirmaciones "
                "y revisa evidencias antes de confiar en la información."
            )

            st.divider()

            # Capacidades principales
            st.markdown("#### ¿Qué puedes analizar?")

            fila_1, fila_2 = st.columns(2)

            with fila_1:
                with st.container(border=True):
                    st.markdown("⚖️ **Sesgos**")
                    st.caption("Detecta prejuicios y generalizaciones.")

                with st.container(border=True):
                    st.markdown("🧩 **Razonamiento**")
                    st.caption("Identifica falacias y contradicciones.")

            with fila_2:
                with st.container(border=True):
                    st.markdown("🔎 **Afirmaciones dudosas**")
                    st.caption("Señala información que requiere evidencia.")

                with st.container(border=True):
                    st.markdown("📚 **Fuentes**")
                    st.caption("Consulta la evidencia disponible.")

            st.divider()

            # Acceso al panel
            # Acceso al panel
            if st.button(
                "🚀 Comenzar análisis · Siguiente",
                type="primary",
                use_container_width=True
            ):
                st.session_state["seccion_activa"] = "Panel principal"
                st.rerun()

            