"""
TrueShield Frontend (Streamlit).

Interfaz de usuario modular, accesible y construida enteramente en español nativo,
diseñada bajo el paradigma funcional y utilizando exclusivamente componentes
nativos de Streamlit y el sistema de temas oficial (.streamlit/config.toml).
"""

from pathlib import Path
import sys

# Configurar resolución de rutas para ejecución agnóstica de Streamlit
def _configurar_resolucion_rutas() -> None:
    directorio_frontend = Path(__file__).resolve().parent
    directorio_raiz = directorio_frontend.parent

    for ruta in (str(directorio_raiz), str(directorio_frontend)):
        if ruta not in sys.path:
            sys.path.insert(0, ruta)

_configurar_resolucion_rutas()

import streamlit as st
from frontend.componentes.navegacion import render_navegacion
from frontend.paginas.acerca import render_pagina_acerca
from frontend.paginas.analisis import render_pagina_analisis
from frontend.paginas.historial import render_pagina_historial
from frontend.paginas.inicio import render_pagina_inicio
from frontend.paginas.resultados import render_pagina_resultados


def configurar_interfaz() -> None:
    """Configura los metadatos y disposición de la aplicación."""
    st.set_page_config(
        page_title="TrueShield - Auditoría Textual y Verificación Fáctica",
        page_icon="🛡️",
        layout="wide",
        initial_sidebar_state="expanded"
    )


def inicializar_estado_sesion() -> None:
    """Inicializa de forma pura e inmutable las variables requeridas en la sesión."""
    valores_predeterminados = {
        "seccion_activa": "Panel principal",
        "historial_auditorias": [],
        "ultimo_resultado": None,
        "contador_limpieza": 0,
        "texto_precargado": "",
    }
    for clave, valor in valores_predeterminados.items():
        if clave not in st.session_state:
            st.session_state[clave] = valor


def enrutar_pagina(seccion: str) -> None:
    """Función despachadora pura para renderizar la página seleccionada."""
    match seccion:
        case "Panel principal":
            render_pagina_inicio()
        case "Analizar texto":
            render_pagina_analisis()
        case "Resultados del análisis":
            render_pagina_resultados()
        case "Historial de análisis":
            render_pagina_historial()
        case "Acerca de TrueShield":
            render_pagina_acerca()
        case _:
            render_pagina_inicio()


def main() -> None:
    """Orquestador principal de la aplicación Streamlit."""
    configurar_interfaz()
    inicializar_estado_sesion()

    seccion_seleccionada = render_navegacion()
    st.session_state["seccion_activa"] = seccion_seleccionada

    enrutar_pagina(seccion_seleccionada)


if __name__ == "__main__":
    main()
