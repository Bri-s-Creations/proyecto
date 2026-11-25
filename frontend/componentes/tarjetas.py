"""
Componente Visual de Tarjetas, Semáforo y Métricas para TrueShield.

Implementado con componentes nativos de Streamlit:
- Semáforo físico tricolor con luces verde, amarilla y roja activas/inactivas.
- Indicadores cuantitativos: Sesgos, Afirmaciones dudosas, Errores de razonamiento y Fuentes.
- Tarjetas compactas e inspectores expandibles para explicaciones detalladas.
"""

from typing import Any, Dict, List
import streamlit as st


def render_semaforo_visual(semaforo: str, resumen: str, explicacion: str) -> None:
    """
    Renderiza un semáforo visual reconocible con sus tres luces (roja, amarilla, verde),
    donde se destaca activamente el estado del dictamen y se apagan las restantes.
    """
    semaforo_normalizado = str(semaforo).lower().strip()

    with st.container(border=True):
        st.markdown("#### 🚦 Semáforo de Evaluación")

        c_rojo, c_amarillo, c_verde = st.columns(3)

        # Luz Roja
        with c_rojo:
            if semaforo_normalizado == "rojo":
                st.error("🔴 **Luz Roja [ACTIVA]**\n\n**Alertas importantes**")
            else:
                st.caption("⚪ Luz Roja *(Inactiva)*")

        # Luz Amarilla
        with c_amarillo:
            if semaforo_normalizado == "amarillo":
                st.warning("🟡 **Luz Amarilla [ACTIVA]**\n\n**Requiere revisión**")
            else:
                st.caption("⚪ Luz Amarilla *(Inactiva)*")

        # Luz Verde
        with c_verde:
            if semaforo_normalizado == "verde":
                st.success("🟢 **Luz Verde [ACTIVA]**\n\n**Sin alertas relevantes**")
            else:
                st.caption("⚪ Luz Verde *(Inactiva)*")

        st.divider()

        # Diagnóstico y criterio del semáforo
        if semaforo_normalizado == "rojo":
            st.error(f"🚨 **Diagnóstico:** {resumen}\n\n🛡️ *Criterio:* {explicacion}")
        elif semaforo_normalizado == "amarillo":
            st.warning(f"⚠️ **Diagnóstico:** {resumen}\n\n🛡️ *Criterio:* {explicacion}")
        else:
            st.success(f"✨ **Diagnóstico:** {resumen}\n\n🛡️ *Criterio:* {explicacion}")


def render_metricas_resumen(metricas: Dict[str, Any], observaciones: List[Dict[str, Any]] = None) -> None:
    """
    Renderiza los cuatro indicadores clave de TrueShield:
    - Posibles sesgos
    - Afirmaciones dudosas
    - Errores de razonamiento
    - Fuentes disponibles
    """
    # Si las métricas directas no vienen precalculadas, se derivan de las observaciones
    if observaciones:
        total_sesgos = sum(
            1 for o in observaciones
            if any(k in o.get("tipo", "") for k in ("Sesgo", "Discriminatoria", "Generalización", "Estereotipo"))
        )
        total_dudosas = sum(
            1 for o in observaciones
            if any(k in o.get("tipo", "") for k in ("Evidencia", "Contexto", "Opinión"))
        )
        total_razonamiento = sum(
            1 for o in observaciones
            if any(k in o.get("tipo", "") for k in ("Contradicción", "Falacia"))
        )
        fuentes_set = {
            f for o in observaciones for f in o.get("fuentes", []) if f
        }
        total_fuentes = len(fuentes_set)
    else:
        total_sesgos = metricas.get("total_sesgos", 0)
        total_dudosas = metricas.get("total_dudosas", 0)
        total_razonamiento = metricas.get("total_razonamiento", 0)
        total_fuentes = metricas.get("total_fuentes", metricas.get("total_respaldadas", 0))

    with st.container(border=True):
        st.markdown("##### 📊 Indicadores Clave del Análisis")

        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.metric(
                label="⚖️ Posibles Sesgos",
                value=total_sesgos,
                help="Prejuicios de género, edad, condición socioeconómica o generalizaciones apresuradas"
            )
        with c2:
            st.metric(
                label="❓ Afirmaciones Dudosas",
                value=total_dudosas,
                help="Afirmaciones sin evidencia suficiente, datos aislados sin contexto u opiniones personales"
            )
        with c3:
            st.metric(
                label="🧩 Errores de Razonamiento",
                value=total_razonamiento,
                help="Contradicciones lógicas internas, falacias argumentativas o contradicciones con hechos oficiales"
            )
        with c4:
            st.metric(
                label="📚 Fuentes Disponibles",
                value=total_fuentes,
                help="Fuentes institucionales, científicas u oficiales consultadas durante la verificación"
            )


def render_detalle_observacion(obs: Dict[str, Any], indice: int) -> None:
    """
    Renderiza una tarjeta compacta expandible para cada observación identificada.
    La explicación completa solo se muestra al expandir el elemento.
    """
    tipo = obs.get("tipo", "Observación")
    severidad = obs.get("nivel_severidad", "Informativa")
    fragmento = obs.get("fragmento", "")
    explicacion = obs.get("explicacion", "")
    motivo = obs.get("motivo", "")
    evidencia = obs.get("evidencia", "")
    fuentes = obs.get("fuentes", [])
    sugerencia = obs.get("sugerencia", "")

    # Icono contextual representativo
    if any(k in tipo for k in ("Sesgo", "Estereotipo", "Discriminatoria")):
        icono = "⚖️"
    elif any(k in tipo for k in ("Generalización", "Contexto", "Evidencia")):
        icono = "❓"
    elif any(k in tipo for k in ("Contradicción", "Falacia")):
        icono = "⚡"
    elif "Opinión" in tipo:
        icono = "💭"
    elif "Respaldada" in tipo:
        icono = "✅"
    else:
        icono = "🔍"

    # Encabezado compacto
    resumen_texto = fragmento[:60] + ("..." if len(fragmento) > 60 else "")
    titulo_expander = f"{icono} #{indice + 1}: {tipo} — *\"{resumen_texto}\"*"

    abierto_defecto = severidad in ("Alta", "Crítica")

    with st.expander(titulo_expander, expanded=abierto_defecto):
        with st.container(border=True):
            st.markdown(f"**Fragmento Analizado:**\n> *\"{fragmento}\"*")

            c_info1, c_info2 = st.columns([2, 1])
            with c_info1:
                st.write(f"**Explicación:** {explicacion}")
                st.caption(f"**Criterio analítico:** {motivo}")
            with c_info2:
                st.markdown(f"**Severidad:** `{severidad}`")
                st.markdown(f"**Tipo:** `{tipo}`")

            if evidencia:
                st.info(f"**Evidencia fáctica:** {evidencia}")

            if fuentes:
                st.caption(f"**Fuentes consultadas:** {', '.join(fuentes)}")

            if sugerencia:
                st.success(f"💡 **Sugerencia de mejora:** {sugerencia}")


def render_lista_recomendaciones(recomendaciones: List[str]) -> None:
    """Renderiza la lista de recomendaciones breves para optimizar el texto."""
    if not recomendaciones:
        return

    with st.container(border=True):
        st.markdown("#### 💡 Recomendaciones para Mejorar el Texto")
        for r in recomendaciones:
            st.markdown(f"• {r}")


def render_fuentes_consultadas(fuentes: List[str]) -> None:
    """Renderiza de forma compacta las fuentes fácticas verificadas."""
    if not fuentes:
        return

    with st.container(border=True):
        st.markdown("#### 📚 Fuentes Consultadas y Contrastadas")
        for f in fuentes:
            st.markdown(f"✓ `{f}`")
