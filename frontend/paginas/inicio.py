"""
Página de Inicio de TrueShield.
"""

import streamlit as st


def render_pagina_inicio() -> None:
    """Renderiza la portada e introducción institucional de TrueShield."""
    st.title("🛡️ TrueShield")
    st.subheader("Herramienta Funcional de Auditoría y Evaluación de Textos")

    with st.container(border=True):
        st.markdown(
            "### ¿Qué es TrueShield?\n"
            "**TrueShield** es una plataforma de software diseñada para auditar textos con rigor epistemológico, "
            "evaluar argumentos y detectar sesgos cognitivos o discriminatorios. "
            "No es un chatbot conversacional ni un buscador convencional; es un motor de análisis crítico "
            "construido bajo los principios de la **Programación Funcional**."
        )

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("#### 🎯 ¿Qué analiza TrueShield?")
            st.markdown(
                "• **Posibles sesgos:** género, edad, nivel socioeconómico y discriminación.\n"
                "• **Estereotipos:** asunciones preconcebidas sobre roles o capacidades.\n"
                "• **Generalizaciones apresuradas:** términos absolutistas (*todos*, *nadie*, *siempre*).\n"
                "• **Contradicciones fácticas e internas:** aserciones incompatibles entre sí o con datos verificados.\n"
                "• **Argumentos y falacias:** ataques personales (*ad hominem*), falsas dicotomías y pendientes resbaladizas.\n"
                "• **Información sin evidencia o huérfana de contexto.**\n"
                "• **Diferenciación de opiniones personales frente a hechos objetivos.**"
            )

    with col2:
        with st.container(border=True):
            st.markdown("#### 🚦 Semáforo Epistemológico")
            st.markdown(
                "• 🟢 **Verde:** no se hallaron inconsistencias ni sesgos con los métodos disponibles. *(No implica demostración absoluta de verdad para afirmaciones fuera de la base fáctica)*.\n\n"
                "• 🟡 **Amarillo:** contiene generalizaciones, opiniones subjetivas, o afirmaciones que demandan evidencia o contexto.\n\n"
                "• 🔴 **Rojo:** presenta contradicciones lógicas graves, afirmaciones desmentidas por registros oficiales o sesgos discriminatorios severos."
            )

    with st.container(border=True):
        st.markdown("#### 🚀 Comience una Auditoría")
        st.write("Pegue cualquier ensayo, declaración, noticia o texto para analizarlo inmediatamente.")
        if st.button("Ir al área de análisis de texto ➡️", type="primary", use_container_width=True):
            st.session_state["seccion_activa"] = "Analizar texto"
            st.rerun()
