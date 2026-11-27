"""
Módulo de Renderizado del Logotipo Oficial de TrueShield.

Carga y renderiza el logotipo vectorial SVG original con escudo geométrico,
lupa integrada, iniciales T y S, y paleta tecnológica.
"""

from pathlib import Path
import streamlit as st


def obtener_ruta_logo() -> Path:
    """Retorna la ruta absoluta hacia el archivo del logotipo SVG."""
    return Path(__file__).resolve().parent.parent / "activos" / "logo_trueshield.svg"


def render_logo(ancho: int = 160) -> None:
    """Renderiza el logotipo SVG utilizando el componente nativo de Streamlit."""
    ruta_logo = obtener_ruta_logo()
    if ruta_logo.exists():
        st.image(str(ruta_logo), width=ancho)
    else:
        st.markdown(f"## 🛡️🔍 **TrueShield**")
