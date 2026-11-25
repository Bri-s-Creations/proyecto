"""
Componente de Formulario de Captura Nativo para TrueShield.

Implementa un mecanismo determinista para limpiar el campo de texto
mediante claves de sesión dinámicas, garantizando que el botón 'Limpiar texto' funcione.
"""

from typing import Tuple
import streamlit as st


def render_formulario_entrada() -> Tuple[str, bool, bool]:
    """
    Renderiza el área de texto y los botones de acción en español nativo.
    Retorna (texto_capturado, click_analizar, click_limpiar).
    """
    if "contador_limpieza" not in st.session_state:
        st.session_state.contador_limpieza = 0

    if "texto_precargado" not in st.session_state:
        st.session_state.texto_precargado = ""

    clave_actual = f"area_texto_auditoria_{st.session_state.contador_limpieza}"

    with st.container(border=True):
        st.markdown("### 📝 Ingreso de Contenido para Auditoría")
        st.caption(
            "Pegue aquí cualquier párrafo, noticia, argumento, publicación en redes sociales, "
            "ensayo académico o respuesta generada por inteligencia artificial que desee auditar."
        )

        texto = st.text_area(
            label="Texto a auditar:",
            value=st.session_state.texto_precargado,
            height=160,
            placeholder="Pegue o escriba aquí el contenido a auditar...",
            key=clave_actual,
            help="El texto será segmentado en proposiciones y evaluado frente a sesgos, falacias y fuentes confiables."
        )

        col_analizar, col_limpiar = st.columns([3, 1])
        with col_analizar:
            boton_analizar = st.button(
                "🔍 Analizar texto",
                type="primary",
                use_container_width=True,
                help="Inicia la auditoría funcional completa"
            )
        with col_limpiar:
            boton_limpiar = st.button(
                "🧹 Limpiar texto",
                use_container_width=True,
                help="Vacía el campo de texto de manera inmediata"
            )

    return texto, boton_analizar, boton_limpiar


def limpiar_formulario() -> None:
    """Efecto funcional puro de reinicio del estado del formulario."""
    st.session_state.contador_limpieza += 1
    st.session_state.texto_precargado = ""
    if "ultimo_resultado" in st.session_state:
        # Se conserva el historial pero se reinicia la entrada
        pass
    st.rerun()
