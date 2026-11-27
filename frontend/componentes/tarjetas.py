"""
Componente visual de tarjetas y semáforo para TrueShield.

Este archivo modifica únicamente la presentación de los resultados.
No realiza análisis ni altera los datos recibidos del backend.
"""

from typing import Any, Dict, List, Optional

import streamlit as st


# =========================================================
# CLASIFICACIÓN DE OBSERVACIONES
# =========================================================

def _obtener_observaciones(
    resultado: Optional[Dict[str, Any]]
) -> List[Dict[str, Any]]:
    """Devuelve las observaciones recibidas."""
    if not resultado:
        return []

    observaciones = resultado.get("observaciones", [])

    if not isinstance(observaciones, list):
        return []

    return [
        item for item in observaciones
        if isinstance(item, dict)
    ]


def _pertenece_a_categoria(
    observacion: Dict[str, Any],
    categoria: str
) -> bool:
    """Clasifica las observaciones según su tipo."""
    tipo = str(observacion.get("tipo", "")).lower()

    if categoria == "sesgos":
        return any(palabra in tipo for palabra in (
            "sesgo",
            "discriminatoria",
            "generalización",
            "generalizacion",
            "estereotipo",
        ))

    if categoria == "dudosas":
        return any(palabra in tipo for palabra in (
            "evidencia",
            "contexto",
            "opinión",
            "opinion",
        ))

    if categoria == "razonamiento":
        return any(palabra in tipo for palabra in (
            "contradicción",
            "contradiccion",
            "falacia",
        ))

    if categoria == "verificadas":
        return tipo in (
            "información respaldada",
            "informacion respaldada",
        )

    return False


# =========================================================
# DETALLES DE LAS OBSERVACIONES
# =========================================================

def _render_detalle_observacion(
    observacion: Dict[str, Any],
    indice: int,
    categoria: str,
) -> None:
    """Muestra los detalles disponibles de una observación."""

    tipo = observacion.get("tipo") or "Observación"
    fragmento = observacion.get("fragmento")
    explicacion = observacion.get("explicacion")
    sugerencia = observacion.get("sugerencia")
    motivo = observacion.get("motivo")
    evidencia = observacion.get("evidencia")

    st.markdown(f"**#{indice} · {tipo}**")

    if fragmento:
        st.markdown(f"> {fragmento}")

    if explicacion:
        etiqueta = (
            "Observación"
            if categoria == "dudosas"
            else "Motivo"
        )
        st.caption(f"🔍 **{etiqueta}:** {explicacion}")

    if motivo:
        st.caption(f"📌 **Qué revisar:** {motivo}")

    if sugerencia:
        st.caption(f"💡 **Sugerencia:** {sugerencia}")

    if evidencia:
        st.caption(f"📖 **Evidencia:** {evidencia}")

    if categoria == "verificadas":
        autor = observacion.get("institucion_o_autor")
        documento = observacion.get("titulo_documento")

        if autor:
            st.caption(f"🏛️ **Institución o autor:** {autor}")

        if documento:
            st.caption(f"📄 **Documento:** {documento}")


# =========================================================
# SEMÁFORO DE EVALUACIÓN
# =========================================================

def render_semaforo_visual(
    semaforo: Optional[str] = None,
    resumen: str = "",
    explicacion: str = "",
) -> None:
    """Muestra los tres niveles y destaca el estado activo."""

    semaforo_norm = (
        str(semaforo).lower().strip()
        if semaforo
        else "espera"
    )

    estados = [
        {
            "clave": "rojo",
            "titulo": "🔴 ROJO",
            "descripcion": (
                "Alertas importantes: sesgos graves, contradicciones "
                "o problemas relevantes."
            ),
            "funcion": st.error,
        },
        {
            "clave": "amarillo",
            "titulo": "🟡 AMARILLO",
            "descripcion": (
                "Requiere revisión: afirmaciones que necesitan "
                "evidencia, contexto o comprobación."
            ),
            "funcion": st.warning,
        },
        {
            "clave": "verde",
            "titulo": "🟢 VERDE",
            "descripcion": (
                "Sin alertas detectadas mediante los métodos disponibles."
            ),
            "funcion": st.success,
        },
    ]

    with st.container(border=True):
        st.markdown("### 🚦 Semáforo de Evaluación")
        st.caption(
            "Los tres colores explican los niveles de alerta de TrueShield."
        )

        columnas = st.columns(3)

        for columna, estado in zip(columnas, estados):
            with columna:
                if semaforo_norm == estado["clave"]:
                    estado["funcion"](
                        f"**{estado['titulo']} · ACTIVO**\n\n"
                        f"{estado['descripcion']}"
                    )
                else:
                    st.markdown(f"**{estado['titulo']}**")
                    st.caption(estado["descripcion"])

        st.divider()

        if semaforo_norm in ("rojo", "amarillo", "verde"):
            if resumen:
                if semaforo_norm == "rojo":
                    st.error(f"**Diagnóstico:** {resumen}")
                elif semaforo_norm == "amarillo":
                    st.warning(f"**Diagnóstico:** {resumen}")
                else:
                    st.success(f"**Diagnóstico:** {resumen}")

            if explicacion:
                st.write(f"**Criterio:** {explicacion}")

            if semaforo_norm == "verde":
                st.caption(
                    "La luz verde no garantiza que toda la información "
                    "sea verdadera; indica que no se detectaron alertas "
                    "con los métodos y fuentes disponibles."
                )
        else:
            st.info(
                "Introduce un texto y selecciona **Analizar texto** "
                "para evaluar sus afirmaciones y activar el semáforo."
            )


# =========================================================
# COMPONENTE DE CADA TARJETA
# =========================================================

def _render_tarjeta(
    columna: Any,
    titulo: str,
    icono: str,
    color: str,
    descripcion: str,
    observaciones: List[Dict[str, Any]],
    categoria: str,
    esperando: bool,
) -> None:
    """Renderiza una tarjeta compacta con detalles desplegables."""

    with columna:
        with st.container(border=True):
            st.markdown(f":{color}[**{titulo}**]")

            if esperando:
                st.caption(descripcion)
                st.caption("En espera del análisis")
                return

            cantidad = len(observaciones)

            st.markdown(f"### {cantidad}")
            st.caption(
                "hallazgo(s)" if cantidad != 1 else "hallazgo"
            )

            if observaciones:
                with st.expander("Consultar detalles"):
                    for indice, observacion in enumerate(
                        observaciones,
                        start=1
                    ):
                        _render_detalle_observacion(
                            observacion,
                            indice,
                            categoria,
                        )

                        if indice < cantidad:
                            st.divider()
            else:
                st.caption(
                    "No se detectaron elementos en esta categoría."
                )


# =========================================================
# CINCO TARJETAS DE RESULTADOS
# =========================================================

def render_cinco_tarjetas(
    resultado: Optional[Dict[str, Any]] = None
) -> None:
    """Presenta las cinco categorías de resultados."""

    st.markdown("### 📋 Resultados de la auditoría")

    esperando = resultado is None
    observaciones = _obtener_observaciones(resultado)

    sesgos = [
        obs for obs in observaciones
        if _pertenece_a_categoria(obs, "sesgos")
    ]

    dudosas = [
        obs for obs in observaciones
        if _pertenece_a_categoria(obs, "dudosas")
    ]

    razonamiento = [
        obs for obs in observaciones
        if _pertenece_a_categoria(obs, "razonamiento")
    ]

    verificadas = [
        obs for obs in observaciones
        if _pertenece_a_categoria(obs, "verificadas")
    ]

    # Primera fila: tres tarjetas.
    fila_uno = st.columns(3)

    _render_tarjeta(
        fila_uno[0],
        "1. Sesgos y prejuicios",
        "⚖️",
        "violet",
        "Identifica estereotipos, discriminación y generalizaciones.",
        sesgos,
        "sesgos",
        esperando,
    )

    _render_tarjeta(
        fila_uno[1],
        "2. Afirmaciones Dudosas",
        "❓",
        "orange",
        "Señala afirmaciones que necesitan evidencia o contexto.",
        dudosas,
        "dudosas",
        esperando,
    )

    _render_tarjeta(
        fila_uno[2],
        "3. Errores de Razonamiento",
        "⚡",
        "red",
        "Localiza contradicciones y falacias argumentativas.",
        razonamiento,
        "razonamiento",
        esperando,
    )

    # Segunda fila: dos tarjetas.
    fila_dos = st.columns(2)

    _render_tarjeta(
        fila_dos[0],
        "4. Afirmaciones Verificadas",
        "🛡️",
        "blue",
        "Muestra afirmaciones respaldadas por fuentes disponibles.",
        verificadas,
        "verificadas",
        esperando,
    )

    # Quinta tarjeta: texto corregido.
    with fila_dos[1]:
        with st.container(border=True):
            st.markdown(":violet[**5. Propuesta de Texto Corregido ✏️ **]")

            if esperando:
                st.caption(
                    "Presenta una propuesta de redacción cuando exista "
                    "información suficiente para justificarla."
                )
                st.caption("En espera del análisis")

            else:
                texto_original = str(
                    resultado.get("texto_original", "") or ""
                )

                texto_propuesto = str(
                    resultado.get("texto_propuesto", "") or ""
                )

                if (
                    texto_propuesto
                    and texto_propuesto.strip()
                    != texto_original.strip()
                ):
                    st.caption(
                        "Propuesta o contenido pendiente de revisión"
                    )

                    with st.expander("Consultar contenido"):
                        st.write(texto_propuesto)

                else:
                    st.caption(
                        "No se recibió una propuesta de redacción diferente."
                    )

                if texto_original:
                    with st.expander("Consultar texto original"):
                        st.write(texto_original)

    # Fuentes contrastadas.
    fuentes = []

    for observacion in observaciones:
        fuentes_observacion = observacion.get("fuentes") or []

        if isinstance(fuentes_observacion, str):
            fuentes_observacion = [fuentes_observacion]

        if isinstance(fuentes_observacion, list):
            for fuente in fuentes_observacion:
                if fuente and fuente not in fuentes:
                    fuentes.append(fuente)

    if not esperando and fuentes:
        with st.expander("📚 Fuentes contrastadas en esta auditoría"):
            for fuente in fuentes:
                st.markdown(f"- {fuente}")

    if not esperando and not verificadas:
        st.caption(
            "La ausencia de una fuente en el catálogo local no demuestra "
            "que una afirmación sea falsa ni que sea una alucinación de IA."
        )