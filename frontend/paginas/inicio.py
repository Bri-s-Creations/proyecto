"""
Pantalla Principal de TrueShield (Panel Principal).

Destaca:
- Logotipo y escudo de TrueShield.
- Título: TrueShield
- Subtítulo: Detector de sesgos y alucinaciones
- Frase principal: «Analiza. Cuestiona. Comprueba.»
- Descripción: Identifica prejuicios, información dudosa y errores en textos generados por personas o inteligencia artificial.
- El cuadro de texto como elemento principal de la pantalla.
- Botón destacado: Analizar texto.
- Semáforo visual con sus tres luces (roja, amarilla y verde).
- Métricas: Sesgos, Afirmaciones dudosas, Errores de razonamiento y Fuentes disponibles.
"""

from datetime import datetime
import os
from typing import Any, Dict, Optional
import requests
import streamlit as st
from frontend.componentes.formulario import limpiar_formulario, render_formulario_entrada
from frontend.componentes.tarjetas import (
    render_detalle_observacion,
    render_fuentes_consultadas,
    render_lista_recomendaciones,
    render_metricas_resumen,
    render_semaforo_visual,
)

URL_BACKEND = os.getenv("BACKEND_URL", "http://127.0.0.1:8000/evaluar")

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
            "`python -m uvicorn backend.main:app --reload --port 8000`"
        )
        return None
    except Exception as ex:
        st.error(f"Error inesperado de comunicación: {ex}")
        return None


def render_pagina_inicio() -> None:
    """Renderiza la pantalla principal tecnológica con el cuadro de texto como protagonista."""
    # 1. Identidad institucional destacada
    st.markdown("# 🛡️ TrueShield")
    st.markdown("### Detector de sesgos y alucinaciones")

    with st.container(border=True):
        c_frase, c_tags = st.columns([2, 1])
        with c_frase:
            st.markdown("#### ✨ *«Analiza. Cuestiona. Comprueba.»*")
            st.caption(
                "Identifica prejuicios, información dudosa y errores en textos "
                "generados por personas o inteligencia artificial."
            )
        with c_tags:
            st.markdown(
                "🛡️ `Seguridad Epistémica`\n\n"
                "⚖️ `Auditoría Crítica`\n\n"
                "🚦 `Semáforo Tricolor`"
            )

    # 2. Selector de ejemplos rápidos con personalidad
    with st.expander("📂 Cargar ejemplos de prueba rápida (1 clic)", expanded=False):
        st.caption("Seleccione cualquiera de los casos obligatorios para probar el análisis en tiempo real:")
        seleccion = st.selectbox(
            "Seleccionar caso:",
            options=["-- Elija un ejemplo de prueba --"] + list(EJEMPLOS_PRUEBA.keys()),
            label_visibility="collapsed"
        )
        if seleccion != "-- Elija un ejemplo de prueba --":
            if st.button("Cargar texto seleccionado"):
                st.session_state.texto_precargado = EJEMPLOS_PRUEBA[seleccion]
                st.rerun()

    # 3. El cuadro de texto como elemento principal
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

    # 4. Resultados visuales inmediatos si existe una evaluación
    if "ultimo_resultado" in st.session_state and st.session_state["ultimo_resultado"]:
        res = st.session_state["ultimo_resultado"]
        observaciones = res.get("observaciones", [])
        metricas = res.get("resumen_metricas", {})

        st.divider()
        st.markdown("### 📊 Resultados del Análisis")

        # Semáforo con sus tres luces
        render_semaforo_visual(
            semaforo=res.get("semaforo", "verde"),
            resumen=res.get("resumen_general", ""),
            explicacion=res.get("explicacion_semaforo", "")
        )

        # Indicadores cuantitativos solicitados
        render_metricas_resumen(metricas, observaciones)

        # Observaciones importantes en tarjetas compactas
        if observaciones:
            st.markdown("##### 🔍 Observaciones Destacadas")
            for idx, obs in enumerate(observaciones):
                render_detalle_observacion(obs, idx)
        else:
            st.success("✨ **Sin observaciones críticas:** El texto mantiene neutralidad y consistencia según las fuentes y métodos disponibles.")

        # Fuentes consultadas
        fuentes_disponibles = list({f for o in observaciones for f in o.get("fuentes", []) if f})
        if fuentes_disponibles:
            render_fuentes_consultadas(fuentes_disponibles)

        # Recomendaciones
        recomendaciones = res.get("recomendaciones", [])
        if recomendaciones:
            render_lista_recomendaciones(recomendaciones)

        col_ir, _ = st.columns([2, 2])
        with col_ir:
            if st.button("Ver informe detallado completo ➡️", use_container_width=True):
                st.session_state["seccion_activa"] = "Resultados detallados"
                st.rerun()
