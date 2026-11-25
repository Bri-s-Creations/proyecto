"""
Componente de Navegación Nativa en Español para TrueShield.
"""

from typing import Tuple
import streamlit as st

OPCIONES_NAVEGACION: Tuple[str, ...] = (
    "Panel principal",
    "Analizar texto",
    "Resultados del análisis",
    "Historial de análisis",
    "Acerca de TrueShield",
)


def render_navegacion() -> str:
    """
    Renderiza la barra de navegación lateral utilizando exclusivamente componentes nativos.
    Retorna la sección seleccionada.
    """
    with st.sidebar:
        st.title("🛡️ TrueShield")
        st.caption("Auditoría Textual y Verificación Fáctica")
        st.divider()

        seleccion = st.radio(
            label="Menú de Navegación:",
            options=OPCIONES_NAVEGACION,
            index=OPCIONES_NAVEGACION.index(st.session_state.get("seccion_activa", "Panel principal")),
            key="selector_navegacion_radio"
        )

        st.divider()
        st.info(
            "💡 **Modo Operativo:**\n\n"
            "• Programación Funcional\n"
            "• Evaluación Heurística y Fáctica\n"
            "• Semáforo Visual Determinista"
        )

    return seleccion
