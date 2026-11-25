"""
TrueShield Frontend (Streamlit).

Interfaz de usuario organizada en funciones modulares y limpias, utilizando
los estilos visuales nativos y predeterminados de Streamlit.
"""

import os
from typing import Any, Dict, Optional
import requests
import streamlit as st

URL_BACKEND_EVALUAR = os.getenv("BACKEND_URL", "http://127.0.0.1:8000/evaluar")


def configurar_interfaz() -> None:
    """Configura las propiedades principales de la página."""
    st.set_page_config(
        page_title="TrueShield - Detector de Sesgos y Veracidad",
        page_icon="🛡️",
        layout="centered"
    )


def inicializar_estado_sesion() -> None:
    """Inicializa de forma pura los valores requeridos en la sesión de Streamlit."""
    if "texto_input" not in st.session_state:
        st.session_state["texto_input"] = ""


def render_encabezado() -> None:
    """Renderiza el título institucional y la descripción general del sistema."""
    st.title("🛡️ TrueShield")
    st.subheader("Detector de Sesgos y Veracidad Fáctica")
    st.info(
        "### ¡Bienvenido a TrueShield!\n"
        "Esta plataforma audita tus textos en tiempo real utilizando una doble capa de evaluación funcional:\n\n"
        "* **Verificación Fáctica Local:** Contrasta afirmaciones contra la base de hechos oficiales "
        "(Universidad de Colima y FIME: carreras, directivos, campus y lema).\n"
        "* **Análisis de Sesgos Sociales:** Detecta sesgos de género, edad y condición socioeconómica.\n\n"
        "*Ingresa cualquier enunciado abajo para realizar la auditoría.*"
    )


def capturar_entrada_usuario() -> tuple[str, bool, bool]:
    """
    Renderiza el área de texto y los controles de acción.
    Retorna una tupla (texto_ingresado, click_analizar, click_limpiar).
    """
    texto = st.text_area(
        label="Ingresa la afirmación o contenido a evaluar:",
        value=st.session_state.get("texto_input", ""),
        height=130,
        placeholder="Escribe aquí el texto que deseas verificar...",
        key="area_texto_evaluacion"
    )

    col1, col2 = st.columns([2, 1])
    with col1:
        boton_analizar = st.button("🔍 Detectar Sesgo y Veracidad", use_container_width=True, type="primary")
    with col2:
        boton_limpiar = st.button("🧹 Limpiar texto", use_container_width=True)

    return texto, boton_analizar, boton_limpiar


def consultar_api_evaluacion(texto: str, url: str = URL_BACKEND_EVALUAR) -> Optional[Dict[str, Any]]:
    """
    Función de comunicación I/O: envía la petición al backend y retorna la respuesta procesada.
    """
    try:
        respuesta = requests.post(
            url,
            json={"texto": texto},
            timeout=5
        )
        if respuesta.status_code == 200:
            return respuesta.json()
        st.error(f"Error en el servidor backend (Código HTTP: {respuesta.status_code}).")
        return None
    except requests.exceptions.ConnectionError:
        st.error(
            "⚠️ No se pudo establecer conexión con el servidor backend. "
            "Asegúrate de que el servicio FastAPI esté ejecutándose en http://127.0.0.1:8000 "
            "(ejecuta: `uvicorn main:app --reload` dentro de la carpeta /backend)."
        )
        return None
    except Exception as ex:
        st.error(f"Error inesperado al conectar con el backend: {ex}")
        return None


def render_resultado_evaluacion(datos: Dict[str, Any]) -> None:
    """Renderiza visualmente el diagnóstico retornado por el backend."""
    semaforo = str(datos.get("semaforo", "")).lower()
    categoria = datos.get("categoria", "Sin categoría")
    nivel_sesgo = datos.get("nivel_sesgo", "0%")
    texto_corregido = datos.get("texto_corregido", "")

    st.divider()

    if semaforo == "verde" or "ninguno" in categoria.lower():
        st.success("✅ **No se detectó información falsa ni sesgos sociales.**")
        st.caption("El texto evaluado cumple con los criterios de veracidad fáctica y neutralidad.")
    else:
        st.error("🚨 **Se ha detectado una inconsistencia o sesgo en el texto.**")

        m1, m2 = st.columns(2)
        with m1:
            st.metric(label="Tipo de Anomalía Detectada", value=categoria)
        with m2:
            st.metric(label="Nivel de Confianza / Sesgo", value=nivel_sesgo)

        st.subheader("💡 Propuesta de Corrección / Hecho Verificado:")
        st.warning(texto_corregido)


def render_pie_pagina() -> None:
    """Renderiza los controles de pie de página y reinicio de estado."""
    st.divider()
    if st.button("⬅️ Restablecer Formulario", use_container_width=False):
        st.session_state["texto_input"] = ""
        st.rerun()


def main() -> None:
    """Función orquestadora principal de la interfaz Streamlit."""
    configurar_interfaz()
    inicializar_estado_sesion()
    render_encabezado()

    texto_ingresado, click_analizar, click_limpiar = capturar_entrada_usuario()

    if click_limpiar:
        st.session_state["texto_input"] = ""
        st.rerun()

    if click_analizar:
        if not texto_ingresado.strip():
            st.warning("⚠️ Por favor ingresa un texto antes de solicitar la evaluación.")
        else:
            st.session_state["texto_input"] = texto_ingresado
            with st.spinner("Auditando información con TrueShield..."):
                resultado = consultar_api_evaluacion(texto_ingresado)
                if resultado is not None:
                    render_resultado_evaluacion(resultado)

    render_pie_pagina()


if __name__ == "__main__":
    main()
