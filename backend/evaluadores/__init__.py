"""
Módulo de Evaluadores Funcionales de TrueShield.
"""

from .segmentador import dividir_en_proposiciones, limpiar_texto
from .sesgos import evaluar_sesgos_en_fragmento
from .generalizaciones import evaluar_generalizaciones_en_fragmento
from .opiniones import evaluar_opiniones_en_fragmento
from .evidencia import evaluar_necesidad_evidencia_en_fragmento
from .argumentos import evaluar_argumentos_y_coherencia
from .hechos import evaluar_hechos_en_fragmento

__all__ = [
    "dividir_en_proposiciones",
    "limpiar_texto",
    "evaluar_sesgos_en_fragmento",
    "evaluar_generalizaciones_en_fragmento",
    "evaluar_opiniones_en_fragmento",
    "evaluar_necesidad_evidencia_en_fragmento",
    "evaluar_argumentos_y_coherencia",
    "evaluar_hechos_en_fragmento",
]
