"""
Página de Resultados Detallados de la Auditoría para TrueShield.
"""

from typing import Any, Dict, List
import streamlit as st
from frontend.componentes.tarjetas import (
    render_detalle_observacion,
    render_lista_recomendaciones,
    render_metricas_resumen,
    render_semaforo_visual,
)


def render_pagina_resultados() -> None:
    """Renderiza el diagnóstico exhaustivo de la última auditoría realizada."""
    st.title("📋 Resultados del análisis")
    st.caption("Diagnóstico pormenorizado, evidencia fáctica y recomendaciones epistémicas.")

    resultado: Dict[str, Any] = st.session_state.get("ultimo_resultado", {})

    if not resultado:
        with st.container(border=True):
            st.info("ℹ️ Aún no se ha realizado ninguna auditoría en la sesión actual.")
            st.write("Para auditar un texto, diríjase a la sección de **Analizar texto** e ingrese una declaración o ensayo.")
            if st.button("Ir a Analizar texto ➡️", type="primary"):
                st.session_state["seccion_activa"] = "Analizar texto"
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

    # 1. Semáforo y diagnóstico principal
    render_semaforo_visual(semaforo, resumen, explicacion)

    # 2. Métricas
    render_metricas_resumen(metricas)

    # 3. Texto auditado
    with st.container(border=True):
        st.markdown("**Texto auditado:**")
        st.write(f"> *\"{texto_original}\"*")

    # 4. Detalle de observaciones
    st.divider()
    st.subheader(f"🔍 Observaciones y Hallazgos Identificados ({len(observaciones)})")

    if not observaciones:
        st.success("✅ No se detectaron anomalías, sesgos ni contradicciones en este texto con las reglas y fuentes actuales.")
    else:
        # Pestañas de filtrado de hallazgos por severidad
        pestana_todas, pestana_criticas, pestana_amarillas, pestana_respaldo = st.tabs([
            f"Todas ({len(observaciones)})",
            f"Críticas / Rojas ({sum(1 for o in observaciones if o.get('nivel_severidad') in ('Alta', 'Crítica') and o.get('tipo') != 'Información Respaldada')})",
            f"Alertas / Amarillas ({sum(1 for o in observaciones if o.get('nivel_severidad') in ('Media', 'Baja') and o.get('tipo') != 'Información Respaldada')})",
            f"Respaldadas ({sum(1 for o in observaciones if o.get('tipo') == 'Información Respaldada')})",
        ])

        with pestana_todas:
            for idx, obs in enumerate(observaciones):
                render_detalle_observacion(obs, idx)

        with pestana_criticas:
            criticas = [o for o in observaciones if o.get("nivel_severidad") in ("Alta", "Crítica") and o.get("tipo") != "Información Respaldada"]
            if not criticas:
                st.info("No hay alertas críticas en esta categoría.")
            for idx, obs in enumerate(criticas):
                render_detalle_observacion(obs, idx)

        with pestana_amarillas:
            amarillas = [o for o in observaciones if o.get("nivel_severidad") in ("Media", "Baja") and o.get("tipo") != "Información Respaldada"]
            if not amarillas:
                st.info("No hay alertas de severidad media o baja.")
            for idx, obs in enumerate(amarillas):
                render_detalle_observacion(obs, idx)

        with pestana_respaldo:
            respaldadas = [o for o in observaciones if o.get("tipo") == "Información Respaldada"]
            if not respaldadas:
                st.info("No se registraron afirmaciones con cotejo fáctico positivo directo.")
            for idx, obs in enumerate(respaldadas):
                render_detalle_observacion(obs, idx)

    # 5. Recomendaciones de mejora
    st.divider()
    render_lista_recomendaciones(recomendaciones)

    # 6. Propuesta de texto / correcciones
    if texto_propuesto and texto_propuesto != texto_original:
        with st.container(border=True):
            st.subheader("📝 Propuesta y Sugerencias de Redacción")
            st.info(texto_propuesto)
