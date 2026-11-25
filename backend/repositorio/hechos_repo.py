"""
Repositorio inmutable de hechos y fuentes verificadas para TrueShield.

Implementado con principios de Programación Funcional:
- Transparencia referencial: lecturas deterministas sin efectos secundarios.
- Cacheo declarativo con functools.lru_cache.
- Soporte para variables de entorno y múltiples ubicaciones canónicas.
"""

from functools import lru_cache
import json
import os
from pathlib import Path
from typing import Any, Dict, Optional


def obtener_ruta_hechos_predeterminada() -> Path:
    """
    Retorna la ruta hacia el archivo de hechos, evaluando primero la variable de
    entorno HECHOS_JSON_PATH, luego la carpeta de datos canónica y finalmente la raíz del backend.
    """
    ruta_env = os.getenv("HECHOS_JSON_PATH")
    if ruta_env and Path(ruta_env).exists():
        return Path(ruta_env)

    directorio_actual = Path(__file__).resolve().parent.parent
    candidatos = (
        directorio_actual / "datos" / "hechos.json",
        directorio_actual / "hechos.json",
        Path.cwd() / "backend" / "datos" / "hechos.json",
        Path.cwd() / "backend" / "hechos.json",
    )

    for candidato in candidatos:
        if candidato.exists():
            return candidato

    # Retorno por defecto al directorio canónico
    return directorio_actual / "datos" / "hechos.json"


@lru_cache(maxsize=1)
def cargar_base_hechos(ruta_archivo: Optional[Path | str] = None) -> Dict[str, Any]:
    """
    Carga de forma inmutable y cacheada la base de conocimiento fáctico en formato JSON.
    """
    ruta = Path(ruta_archivo) if ruta_archivo else obtener_ruta_hechos_predeterminada()
    if not ruta.exists():
        return {
            "universidad_colima": {},
            "fime": {},
            "otras_carreras_udec": [],
            "ciencia_y_tecnologia": [],
            "salud_y_medicina": [],
            "medio_ambiente": [],
        }

    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)


def obtener_seccion_hechos(seccion: str, base_hechos: Optional[Dict[str, Any]] = None) -> Any:
    """Función pura que obtiene una sección específica del repositorio de hechos."""
    base = base_hechos if base_hechos is not None else cargar_base_hechos()
    return base.get(seccion, {})
