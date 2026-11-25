"""
Componente de Navegación Nativa en Español para TrueShield.
"""

from typing import Tuple
import streamlit as st

OPCIONES_NAVEGACION: Tuple[str, ...] = (
    "Panel principal",
    "Resultados detallados",
    "Historial de análisis",
    "Acerca de TrueShield",
)


def render_navegacion() -> str:
    """
    Renderiza la barra de navegación lateral con identidad visual tecnológica,
    iconos representativos y lema institucional.
    """
    with st.sidebar:
        st.markdown("## 🛡️ TrueShield")
        st.caption("**Detector de sesgos y alucinaciones**")
        st.markdown("✨ *«Analiza. Cuestiona. Comprueba.»*")

        st.divider()

        seccion_actual = st.session_state.get("seccion_activa", "Panel principal")
        indice_defecto = OPCIONES_NAVEGACION.index(seccion_actual) if seccion_actual in OPCIONES_NAVEGACION else 0

        seleccion = st.radio(
            label="Menú de Navegación:",
            options=OPCIONES_NAVEGACION,
            index=indice_defecto,
            key="selector_navegacion_radio"
        )

        st.divider()

        with st.container(border=True):
            st.markdown("##### ⚙️ Estado del Sistema")
            st.markdown(
                "• 🛡️ **Protección:** Activa\n"
                "• 🚦 **Semáforo:** Tricolor Dinámico\n"
                "• ⚡ **Paradigma:** Funcional Puro\n"
                "• 🔒 **Privacidad:** 100% Local"
            )

        st.caption("TrueShield v3.0 • Universidad de Colima (FIME)")

    return seleccion
