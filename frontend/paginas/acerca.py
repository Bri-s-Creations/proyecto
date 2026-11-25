"""
Página Acerca de TrueShield.
"""

import streamlit as st


def render_pagina_acerca() -> None:
    """Expone de forma breve y visual el objetivo, principios de diseño y limitaciones."""
    st.markdown("# 🛡️ Acerca de TrueShield")
    st.markdown("### Detector de sesgos y alucinaciones")
    st.markdown("✨ *«Analiza. Cuestiona. Comprueba.»*")

    with st.container(border=True):
        st.markdown("#### 🎯 Propósito del Proyecto")
        st.write(
            "TrueShield es un motor analítico y crítico diseñado para auditar textos con rigor epistemológico. "
            "No es un chatbot conversacional ni un buscador simple: evalúa textos generados por humanos o IA "
            "para identificar sesgos cognitivos, afirmaciones dudosas y errores de razonamiento."
        )

    c1, c2 = st.columns(2)

    with c1:
        with st.container(border=True):
            st.markdown("#### 🧩 Programación Funcional")
            st.markdown(
                "• ⚡ **Funciones Puras:** Determinismo estricto sin efectos secundarios.\n"
                "• 🔒 **Inmutabilidad:** Estructuras `frozen` y modelos validados.\n"
                "• 🎯 **Pattern Matching:** Clasificación determinista con `match...case`.\n"
                "• 🧱 **Separación I/O:** Núcleo analítico desacoplado de FastAPI y Streamlit."
            )

    with c2:
        with st.container(border=True):
            st.markdown("#### ⚖️ Rigor Epistemológico")
            st.markdown(
                "• 🛡️ **Humildad Epistémica:** Lo desconocido **no** se clasifica como falso.\n"
                "• 🚦 **Semáforo No Dogmático:** La luz verde no certifica verdades absolutas.\n"
                "• 📊 **Sin Métricas Simuladas:** No se inventan porcentajes artificiales.\n"
                "• 📚 **Fuentes Contrastadas:** Cotejo frente a bases fácticas verificadas."
            )

    with st.container(border=True):
        st.markdown("#### 🌐 Ámbitos Temáticos Cubiertos")
        st.markdown(
            "`🏛️ Educación y Sociedad` • `🔬 Ciencia y Tecnología` • "
            "`🏥 Salud y Medicina` • `🌍 Medio Ambiente` • "
            "`🏛️ Universidad de Colima y FIME (Fuente Especializada)`"
        )
