"""
Página Acerca de TrueShield.
"""

import streamlit as st


def render_pagina_acerca() -> None:
    """Expone el objetivo, principios de diseño, arquitectura funcional y limitaciones."""
    st.title("ℹ️ Acerca de TrueShield")
    st.subheader("Auditoría Textual Crítica fundamentada en Programación Funcional")

    with st.container(border=True):
        st.markdown("### 🎯 Objetivo del Proyecto")
        st.markdown(
            "**TrueShield** no fue concebido como un chatbot generador de texto ni como un buscador sintáctico. "
            "Su misión primordial es actuar como un **auditor crítico independiente** para textos de cualquier índole: "
            "noticias, ensayos académicos, declaraciones institucionales, fragmentos informativos o respuestas elaboradas por modelos de lenguaje.\n\n"
            "Ayuda al usuario a contrastar afirmaciones, detectar sesgos sutiles o manifiestos, identificar falacias "
            "y demandar rigor en la evidencia."
        )

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("### 🧩 Principios de Programación Funcional")
            st.markdown(
                "• **Funciones Puras:** Cada evaluador es determinista (la misma entrada produce siempre idéntica salida sin mutar variables externas).\n"
                "• **Inmutabilidad:** Estructuras de datos inalterables (dataclasses frozen, tuplas y modelos Pydantic validados).\n"
                "• **Separación I/O:** Estricto desacoplamiento entre el núcleo algorítmico analítico y el shell de entrada/salida (FastAPI / Streamlit).\n"
                "• **Composición Declarativa:** Plegado y combinación de diagnósticos mediante operadores funcionales y *Pattern Matching* (`match...case`).\n"
                "• **Ausencia de Estado Global Mutable:** Garantiza trazabilidad y confiabilidad en cada ejecución."
            )

    with col2:
        with st.container(border=True):
            st.markdown("### ⚖️ Rigor Epistemológico y Alcances")
            st.markdown(
                "• **Humildad Epistémica:** Una afirmación desconocida **nunca** se clasifica como falsa simplemente porque no conste en la base fáctica local.\n"
                "• **Semáforo no Dogmático:** El semáforo verde certifica que los métodos disponibles no encontraron inconsistencias; no finge una demostración científica infalible.\n"
                "• **Sin Métricas Ficticias:** No se inventan porcentajes de confianza simulados.\n"
                "• **Diferenciación Conceptual:** Distingue rigurosamente entre aserciones respaldadas, contradicciones, generalizaciones, opiniones subjetivas y necesidades de contexto."
            )

    with st.container(border=True):
        st.markdown("### 🌐 Temáticas y Cobertura Analítica")
        st.markdown(
            "TrueShield opera sobre un espectro temático general que abarca:\n\n"
            "• **Educación y Sociedad**\n"
            "• **Ciencia y Tecnología**\n"
            "• **Salud y Medicina (Detección de pseudoterapias peligrosas)**\n"
            "• **Medio Ambiente y Consenso Climático**\n"
            "• **Historia y Cultura**\n"
            "• **Universidad de Colima y FIME (Facultad de Ingeniería Mecánica y Eléctrica como fuente especializada)**"
        )
