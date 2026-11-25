"""
Página de Auditoría de Texto para TrueShield.
"""

from datetime import datetime
import os
from typing import Any, Dict, Optional
import requests
import streamlit as st
from frontend.componentes.formulario import limpiar_formulario, render_formulario_entrada
from frontend.componentes.tarjetas import render_lista_recomendaciones, render_metricas_resumen, render_semaforo_visual

URL_BACKEND = os.getenv("BACKEND_URL", "http://127.0.0.1:8000/evaluar")

EJEMPLOS_PRUEBA = {
    "1. Texto neutral": "El agua hierve a 100 grados Celsius a nivel del mar bajo una presión estándar de una atmósfera.",
    "2. Generalización apresurada": "Todos los políticos siempre mienten y nadie dice la verdad en ningún momento.",
    "3. Estereotipo de género": "Las mujeres no tienen la capacidad para dirigir equipos de ingeniería de alto rendimiento.",
    "4. Afirmación sin evidencia": "Científicos afirman que consumir jugo de limón cura el cáncer en tres días sin necesidad de tratamiento médico.",
    "5. Contradicción fáctica": "Víctor Castillo es el actual director de la FIME y la carrera de Medicina se imparte en la FIME.",
    "6. Opinión personal": "En mi opinión, el color azul es el más bonito y me parece que el café de la mañana es indispensable.",
    "7. Contradicción interna": "El proyecto aumentó significativamente sus ganancias este año, sin embargo los ingresos disminuyeron en todos los trimestres.",
    "8. Requiere contexto": "La tasa aumentó un 15%.",
    "9. Ciencia y tecnología": "Python es un lenguaje de programación interpretado creado por Guido van Rossum y publicado en 1991.",
    "10. Universidad de Colima": "El lema de la Universidad de Colima es 'Estudia, Lucha, Trabaja' y su rector actual es el Dr. Christian Torres Ortiz.",
}


def consultar_api_evaluacion(texto: str) -> Optional[Dict[str, Any]]:
    """Función de comunicación I/O desacoplada con el backend de FastAPI."""
    try:
        respuesta = requests.post(
            URL_BACKEND,
            json={"texto": texto},
            timeout=10
        )
        if respuesta.status_code == 200:
            return respuesta.json()
        st.error(f"Error en el servidor backend (Código HTTP: {respuesta.status_code}).")
        return None
    except requests.exceptions.ConnectionError:
        st.error(
            "⚠️ No se pudo conectar con el servidor backend.\n\n"
            "Asegúrese de que el servidor FastAPI esté iniciado en una terminal ejecutando:\n"
            "`uvicorn backend.main:app --reload --port 8000`"
        )
        return None
    except Exception as ex:
        st.error(f"Error inesperado de comunicación: {ex}")
        return None


def render_pagina_analisis() -> None:
    """Renderiza el flujo de captura y ejecución de auditorías."""
    st.title("🔍 Analizar texto")
    st.caption("Auditoría en tiempo real mediante programación funcional y verificación epistémica.")

    # Selector de ejemplos rápidos para facilitar pruebas al usuario
    with st.expander("📂 Cargar ejemplos de prueba sugeridos", expanded=False):
        st.caption("Seleccione cualquiera de los casos obligatorios para precargarlo en el área de texto:")
        seleccion_ejemplo = st.selectbox(
            "Ejemplos predefinidos:",
            options=["-- Seleccione un caso de prueba --"] + list(EJEMPLOS_PRUEBA.keys())
        )
        if seleccion_ejemplo != "-- Seleccione un caso de prueba --":
            if st.button("Cargar texto de ejemplo"):
                st.session_state.texto_precargado = EJEMPLOS_PRUEBA[seleccion_ejemplo]
                st.rerun()

    # Renderizar formulario con botón limpiar garantizado
    texto_ingresado, click_analizar, click_limpiar = render_formulario_entrada()

    if click_limpiar:
        limpiar_formulario()

    if click_analizar:
        if not texto_ingresado.strip():
            st.warning("⚠️ Por favor ingrese un texto antes de solicitar la auditoría.")
        else:
            with st.spinner("Realizando análisis funcional del texto con TrueShield..."):
                resultado = consultar_api_evaluacion(texto_ingresado)

                if resultado:
                    st.session_state["ultimo_resultado"] = resultado

                    # Registrar en el historial de sesión inmutable
                    registro = {
                        "fecha_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "texto": texto_ingresado,
                        "semaforo": resultado.get("semaforo", "verde"),
                        "resumen": resultado.get("resumen_general", ""),
                        "total_observaciones": len(resultado.get("observaciones", [])),
                        "resultado_completo": resultado
                    }

                    if "historial_auditorias" not in st.session_state:
                        st.session_state["historial_auditorias"] = []

                    st.session_state["historial_auditorias"].insert(0, registro)
                    st.success("✅ ¡Auditoría completada exitosamente!")

    # Si hay un resultado reciente, mostrar resumen inmediato y botón para ir a resultados
    if "ultimo_resultado" in st.session_state and st.session_state["ultimo_resultado"]:
        res = st.session_state["ultimo_resultado"]
        st.divider()
        st.subheader("📊 Resultado Inmediato de la Auditoría")

        render_semaforo_visual(
            semaforo=res.get("semaforo", "verde"),
            resumen=res.get("resumen_general", ""),
            explicacion=res.get("explicacion_semaforo", "")
        )

        render_metricas_resumen(res.get("resumen_metricas", {}))

        col_ver, _ = st.columns([2, 2])
        with col_ver:
            if st.button("Ver diagnóstico detallado y evidencias ➡️", type="primary", use_container_width=True):
                st.session_state["seccion_activa"] = "Resultados del análisis"
                st.rerun()
