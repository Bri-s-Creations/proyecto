"""
Componente de Formulario de Captura Nativo para TrueShield.

Garantiza:
- El cuadro de texto como elemento principal y destacado de la pantalla.
- Botones destacados de acción con iconos visuales (🛡️ Analizar texto / 🧹 Limpiar texto).
- Reseteo garantizado mediante claves dinámicas de sesión.
- Contador de palabras y caracteres en tiempo real.
"""

from typing import Tuple
import streamlit as st


def render_formulario_entrada() -> Tuple[str, bool, bool]:
    """
    Renderiza el área principal de captura con diseño tecnológico y limpio.
    Retorna (texto_capturado, click_analizar, click_limpiar).
    """
    if "contador_limpieza" not in st.session_state:
        st.session_state.contador_limpieza = 0

    if "texto_precargado" not in st.session_state:
        st.session_state.texto_precargado = ""

    clave_actual = f"area_texto_auditoria_{st.session_state.contador_limpieza}"

    with st.container(border=True):
        st.markdown("### 🛡️🔍 Área Principal de Auditoría")
        st.caption(
            "Pegue o escriba aquí el contenido que desea auditar: un párrafo, noticia, publicación, "
            "ensayo, argumento o respuesta generada por inteligencia artificial."
        )

        texto = st.text_area(
            label="Contenido a auditar:",
            value=st.session_state.texto_precargado,
            height=180,
            placeholder="Escriba o pegue aquí el texto a auditar (ej. un párrafo, noticia, argumento o respuesta de IA)...",
            key=clave_actual,
            help="TrueShield segmentará el texto en proposiciones y evaluará sesgos, falacias y fuentes verificadas."
        )

        # Micro-indicadores visuales tecnológicos de longitud
        num_palabras = len(texto.split()) if texto.strip() else 0
        num_caracteres = len(texto)
        st.caption(f"📊 **Longitud:** `{num_palabras}` palabras • `{num_caracteres}` caracteres • `Modo Funcional Puro`")

        c_analizar, c_limpiar = st.columns([3, 1])
        with c_analizar:
            boton_analizar = st.button(
                "🛡️ Analizar texto",
                type="primary",
                use_container_width=True,
                help="Ejecuta la auditoría funcional completa del texto"
            )
        with c_limpiar:
            boton_limpiar = st.button(
                "🧹 Limpiar texto",
                use_container_width=True,
                help="Vacía el cuadro de texto de forma inmediata"
            )

    return texto, boton_analizar, boton_limpiar


def limpiar_formulario() -> None:
    """Efecto funcional puro de reinicio del estado del formulario y de los resultados."""
    st.session_state.contador_limpieza += 1
    st.session_state.texto_precargado = ""
    st.session_state.ultimo_resultado = None
    st.rerun()
