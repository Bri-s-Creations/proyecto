"""
Componente de Navegación Nativa en Español para TrueShield.
"""

from typing import Tuple
import streamlit as st
from frontend.componentes.logo import render_logo

OPCIONES_NAVEGACION: Tuple[str, ...] = (
    "Portada de bienvenida",
    "Panel principal",
    "Historial de análisis",
    "Acerca de TrueShield",
)


def render_navegacion() -> str:
    """
    Renderiza la barra de navegación lateral con identidad visual tecnológica,
    logotipo oficial, enlaces y estado del sistema.
    Sincroniza de forma reactiva y pura el estado de la sesión.
    """
    with st.sidebar:
        render_logo(ancho=90)
        st.markdown("## TrueShield")
        st.caption("**Detector de sesgos y alucinaciones**")
        st.markdown("✨ *«Analiza. Cuestiona. Comprueba.»*")

        st.divider()

        seccion_actual = st.session_state.get("seccion_activa", "Portada de bienvenida")
        indice_defecto = OPCIONES_NAVEGACION.index(seccion_actual) if seccion_actual in OPCIONES_NAVEGACION else 0

        seleccion = st.radio(
            label="Menú de Navegación:",
            options=OPCIONES_NAVEGACION,
            index=indice_defecto
        )

        if seleccion != seccion_actual:
            st.session_state["seccion_activa"] = seleccion
            st.rerun()

        st.divider()

        with st.container(border=True):
            st.markdown("##### ⚙️ Estado del Sistema")
            st.markdown(
                "• 🛡️ **Protección:** Activa\n"
                "• 🚦 **Semáforo:** Tricolor Dinámico\n"
                "• 📋 **Tarjetas:** 5 Paneles Activos\n"
                "• ⚡ **Paradigma:** Funcional Puro\n"
                "• 🔒 **Privacidad:** 100% Local"
            )

        st.caption("TrueShield v3.1 • Universidad de Colima (FIME)")

    return seleccion
