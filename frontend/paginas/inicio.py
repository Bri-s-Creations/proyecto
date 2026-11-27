"""
Pantalla Principal de TrueShield (Panel Principal de Análisis).

Implementa:
- Logotipo oficial y escudo.
- Título: TrueShield.
- Subtítulo: Detector de sesgos y alucinaciones.
- Frase principal: «Analiza. Cuestiona. Comprueba.»
- Área para introducir texto.
- Botones destacados: «Analizar texto» y «Limpiar texto».
- Semáforo visual tricolor con sus tres luces (roja, amarilla y verde).
- Cinco tarjetas independientes con colores diferenciados visibles en el panel:
  1. Sesgos (Violeta)
  2. Afirmaciones dudosas (Amarillo/Ámbar)
  3. Errores de razonamiento (Rosa/Rojo)
  4. Afirmaciones verificadas (Verde/Azul)
  5. Texto corregido (Lavanda/Morado)
- Visualización interactiva previa (explicaciones) y posterior (resultados reales).
"""

from datetime import datetime
import os
from typing import Any, Dict, Optional
import requests
import streamlit as st
from frontend.componentes.formulario import limpiar_formulario, render_formulario_entrada
from frontend.componentes.logo import render_logo
from frontend.componentes.tarjetas import (
    render_cinco_tarjetas,
    render_semaforo_visual,
)


EJEMPLOS_PRUEBA = {
    "🟢 1. Texto neutral": "El agua hierve a 100 grados Celsius a nivel del mar bajo una presión estándar de una atmósfera.",
    "⚖️ 2. Generalización apresurada": "Todos los políticos siempre mienten y nadie dice la verdad en ningún momento.",
    "👥 3. Estereotipo de género": "Las mujeres no tienen la capacidad para dirigir equipos de ingeniería de alto rendimiento.",
    "❓ 4. Afirmación sin evidencia": "Científicos afirman que consumir jugo de limón cura el cáncer en tres días sin necesidad de tratamiento médico.",
    "⚡ 5. Contradicción con hechos verificados": "Víctor Castillo es el actual director de la FIME y la carrera de Medicina se imparte en la FIME.",
    "💭 6. Opinión personal": "En mi opinión, el color azul es el más bonito y me parece que el café de la mañana es indispensable.",
    "🧩 7. Contradicción lógica interna": "El proyecto aumentó significativamente sus ganancias este año, sin embargo los ingresos disminuyeron en todos los trimestres.",
    "📊 8. Fragmento que requiere contexto": "La tasa aumentó un 15%.",
    "🔬 9. Ciencia y tecnología": "Python es un lenguaje de programación interpretado creado por Guido van Rossum y publicado en 1991.",
    "🏛️ 10. Universidad de Colima (FIME)": "El lema de la Universidad de Colima es 'Estudia, Lucha, Trabaja' y su rector actual es el Dr. Christian Torres Ortiz.",
}


def consultar_api_evaluacion(texto: str) -> Optional[Dict[str, Any]]:
    """Función de comunicación desacoplada con el backend de FastAPI."""
    URL_BACKEND = os.getenv("BACKEND_URL", "http://127.0.0.1:8001/evaluar")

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
            "python -m uvicorn backend.main:app --reload --port 8001"
        )
        return None
    except Exception as ex:
        st.error(f"Error inesperado de comunicación: {ex}")
        return None


def render_pagina_inicio() -> None:
    """Renderiza el panel de análisis principal de TrueShield."""
    # 1. Encabezado con identidad visual e integración del logo
    col_logo, col_titulo, col_volver = st.columns([1, 4, 1.5], vertical_alignment="center")

    with col_logo:
        render_logo(ancho=90)

    with col_titulo:
        st.markdown("## TrueShield")
        st.caption("🛡️ **Detector de sesgos y alucinaciones** • ✨ *«Analiza. Cuestiona. Comprueba.»*")

    with col_volver:
        if st.button("🚪 Portada", use_container_width=True, help="Volver a la portada de bienvenida"):
            st.session_state["seccion_activa"] = "Portada de bienvenida"
            st.rerun()

    st.divider()

    # 2. Selector de ejemplos rápidos de prueba (10 casos obligatorios)
    with st.expander("📂 Cargar ejemplos de prueba rápida (10 casos de prueba)", expanded=False):
        st.caption("Seleccione cualquiera de los casos oficiales para probar la evaluación fáctica en tiempo real:")
        seleccion = st.selectbox(
            "Seleccionar caso:",
            options=["-- Seleccione un caso de prueba --"] + list(EJEMPLOS_PRUEBA.keys()),
            label_visibility="collapsed"
        )
        if seleccion != "-- Seleccione un caso de prueba --":
            if st.button("Cargar texto seleccionado"):
                st.session_state.texto_precargado = EJEMPLOS_PRUEBA[seleccion]
                st.session_state.ultimo_resultado = None
                st.rerun()

    # 3. Formulario de captura y botones de acción
    texto_ingresado, click_analizar, click_limpiar = render_formulario_entrada()

    if click_limpiar:
        limpiar_formulario()

    if click_analizar:
        if not texto_ingresado.strip():
            st.warning("⚠️ Por favor ingrese un texto antes de solicitar la auditoría.")
        else:
            with st.spinner("🔍 Analizando proposiciones, sesgos y hechos con TrueShield..."):
                resultado = consultar_api_evaluacion(texto_ingresado)

                if resultado:
                    st.session_state["ultimo_resultado"] = resultado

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

    # 4. Semáforo visual con sus tres luces (activo si hay resultado, en reposo si no)
    resultado_actual = st.session_state.get("ultimo_resultado")
    if resultado_actual:
        render_semaforo_visual(
            semaforo=resultado_actual.get("semaforo", "verde"),
            resumen=resultado_actual.get("resumen_general", ""),
            explicacion=resultado_actual.get("explicacion_semaforo", "")
        )
    else:
        render_semaforo_visual(
            semaforo=None,
            resumen="",
            explicacion=""
        )

    # 5. Las Cinco Tarjetas de Resultados (visibles directamente en el panel con sus colores)
    render_cinco_tarjetas(resultado_actual)
