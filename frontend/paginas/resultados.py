"""
Página de Resultados Detallados de la Auditoría para TrueShield.

Presenta los hallazgos de forma visual, breve y organizada:
- Semáforo con luces verde, amarilla y roja.
- Número de posibles sesgos, afirmaciones dudosas, errores de razonamiento y fuentes.
- Observaciones importantes en tarjetas compactas.
- Fuentes disponibles y recomendaciones accionables.
"""

from typing import Any, Dict, List
import streamlit as st
from frontend.componentes.tarjetas import (
    render_detalle_observacion,
    render_fuentes_consultadas,
    render_lista_recomendaciones,
    render_metricas_resumen,
    render_semaforo_visual,
)


def render_pagina_resultados() -> None:
    """Renderiza el informe detallado de la última auditoría realizada."""
    st.markdown("# 📊 Resultados Detallados del Análisis")
    st.caption("Diagnóstico pormenorizado, semáforo tricolor, evidencia fáctica y recomendaciones.")

    resultado: Dict[str, Any] = st.session_state.get("ultimo_resultado", {})

    if not resultado:
        with st.container(border=True):
            st.info("ℹ️ Aún no se ha realizado ninguna auditoría en la sesión actual.")
            st.write("Ingrese una declaración o texto en el **Panel principal** para ver aquí el desglose analítico completo.")
            if st.button("Ir al Panel principal ➡️", type="primary"):
                st.session_state["seccion_activa"] = "Panel principal"
                st.rerun()
        return

    semaforo = resultado.get("semaforo", "verde")
    resumen = resultado.get("resumen_general", "")
    explicacion = resultado.get("explicacion_semaforo", "")
    observaciones: List[Dict[str, Any]] = resultado.get("observaciones", [])
    recomendaciones: List[str] = resultado.get("recomendaciones", [])
    texto_original = resultado.get("texto_original", "")
    texto_propuesto = resultado.get("texto_propuesto", "")
    metricas = resultado.get("resumen_metricas", {})

    # 1. Semáforo visual con sus tres luces
    render_semaforo_visual(semaforo, resumen, explicacion)

    # 2. Métricas compactas
    render_metricas_resumen(metricas, observaciones)

    # 3. Texto auditado en tarjeta compacta
    with st.container(border=True):
        st.markdown("##### 📝 Texto Evaluado:")
        st.write(f"> *\"{texto_original}\"*")

    # 4. Observaciones clasificadas con pestañas compactas
    st.divider()
    st.markdown(f"#### 🔍 Observaciones Identificadas ({len(observaciones)})")

    if not observaciones:
        st.success("✅ **Sin inconsistencias:** El texto analizado no presenta sesgos ni contradicciones según las reglas y bases actuales.")
    else:
        # Pestañas de filtrado visual
        p_todas, p_criticas, p_amarillas, p_respaldo = st.tabs([
            f"Todas ({len(observaciones)})",
            f"🔴 Alertas Rojas ({sum(1 for o in observaciones if o.get('nivel_severidad') in ('Alta', 'Crítica') and o.get('tipo') != 'Información Respaldada')})",
            f"🟡 Alertas Amarillas ({sum(1 for o in observaciones if o.get('nivel_severidad') in ('Media', 'Baja') and o.get('tipo') != 'Información Respaldada')})",
            f"🟢 Respaldadas ({sum(1 for o in observaciones if o.get('tipo') == 'Información Respaldada')})",
        ])

        with p_todas:
            for idx, obs in enumerate(observaciones):
                render_detalle_observacion(obs, idx)

        with p_criticas:
            criticas = [o for o in observaciones if o.get("nivel_severidad") in ("Alta", "Crítica") and o.get("tipo") != "Información Respaldada"]
            if not criticas:
                st.info("✨ No se detectaron alertas de nivel crítico o alto.")
            for idx, obs in enumerate(criticas):
                render_detalle_observacion(obs, idx)

        with p_amarillas:
            amarillas = [o for o in observaciones if o.get("nivel_severidad") in ("Media", "Baja") and o.get("tipo") != "Información Respaldada"]
            if not amarillas:
                st.info("✨ No se detectaron alertas de severidad media o leve.")
            for idx, obs in enumerate(amarillas):
                render_detalle_observacion(obs, idx)

        with p_respaldo:
            respaldadas = [o for o in observaciones if o.get("tipo") == "Información Respaldada"]
            if not respaldadas:
                st.info("ℹ️ No hay aserciones con respaldo explícito en la base fáctica local.")
            for idx, obs in enumerate(respaldadas):
                render_detalle_observacion(obs, idx)

    # 5. Fuentes consultadas y disponibles
    fuentes_disponibles = list({f for o in observaciones for f in o.get("fuentes", []) if f})
    if fuentes_disponibles:
        st.divider()
        render_fuentes_consultadas(fuentes_disponibles)

    # 6. Recomendaciones
    if recomendaciones:
        st.divider()
        render_lista_recomendaciones(recomendaciones)

    # 7. Sugerencia de redacción alternativa
    if texto_propuesto and texto_propuesto != texto_original:
        with st.container(border=True):
            st.markdown("##### ✏️ Sugerencias de Redacción y Corrección:")
            st.info(texto_propuesto)
