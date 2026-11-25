"""
Módulo de compatibilidad hacia atrás para hechos institucionales y generales.
Delega al nuevo repositorio funcional y evaluador de hechos.
"""

from typing import Any, Dict, Optional
from backend.repositorio.hechos_repo import (
    cargar_base_hechos,
    obtener_ruta_hechos_predeterminada,
    obtener_seccion_hechos,
)
from backend.evaluadores.hechos import evaluar_hechos_en_fragmento


def cargar_hechos(ruta_archivo: Optional[Any] = None) -> Dict[str, Any]:
    """Carga la base de hechos delegando al repositorio funcional."""
    return cargar_base_hechos(ruta_archivo)


def validar_hechos(texto: str, base_hechos: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Función de compatibilidad con versiones anteriores:
    Retorna un diccionario indicando si hay contradicción o falsedad fáctica.
    """
    datos = base_hechos if base_hechos is not None else cargar_base_hechos()
    hallazgos = evaluar_hechos_en_fragmento(texto, datos)

    for h in hallazgos:
        if h.tipo == "Contradicción con Hechos Verificados":
            return {
                "es_falso": True,
                "categoria": h.tipo,
                "porcentaje": "98%",
                "texto_correcto": h.evidencia or h.explicacion
            }

    return {"es_falso": False}


verificar_hecho = validar_hechos
