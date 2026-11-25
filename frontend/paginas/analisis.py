"""
Página de Análisis Textual para TrueShield.
Delega al panel principal para mantener una experiencia visual unificada.
"""

from frontend.paginas.inicio import render_pagina_inicio


def render_pagina_analisis() -> None:
    """Renderiza la experiencia unificada del panel principal de auditoría."""
    render_pagina_inicio()
