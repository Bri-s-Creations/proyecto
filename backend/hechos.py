"""
Módulo de Verificación Fáctica (Ground Truth) para TrueShield.

Implementado bajo principios de Programación Funcional:
- Sin variables globales mutables ni código suelto.
- Funciones puras con transparencia referencial.
- Carga declarativa de datos desde hechos.json.
- Composición funcional de reglas de validación.
"""

from functools import lru_cache
import json
import os
from pathlib import Path
from typing import Any, Callable, Dict, Optional, Tuple


def obtener_ruta_hechos_predeterminada() -> Path:
    """Retorna la ruta predeterminada al archivo de hechos JSON, soportando variable de entorno."""
    ruta_env = os.getenv("HECHOS_JSON_PATH")
    if ruta_env:
        return Path(ruta_env)
    return Path(__file__).resolve().parent / "hechos.json"


@lru_cache(maxsize=1)
def cargar_hechos(ruta_archivo: Optional[Path | str] = None) -> Dict[str, Any]:
    """
    Carga de forma pura e inmutable la base de hechos verificados desde un archivo JSON.
    Utiliza lru_cache para evitar lecturas redundantes en disco manteniendo determinismo.
    """
    ruta = Path(ruta_archivo) if ruta_archivo else obtener_ruta_hechos_predeterminada()
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)


def validar_carreras_fime(texto_lower: str, base_hechos: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Regla pura: verifica afirmaciones sobre carreras de la FIME."""
    palabras_clave_fime = ("fime", "facultad de ingeniería mecánica", "facultad de ingenieria mecanica")
    es_contexto_fime = any(kw in texto_lower for kw in palabras_clave_fime) or "facultad" in texto_lower

    if not es_contexto_fime:
        return None

    otras_carreras = base_hechos.get("otras_carreras_udec", [])
    carreras_fime_aliases = tuple(base_hechos.get("fime", {}).get("aliases_carreras", []))
    carreras_oficiales = ", ".join(base_hechos.get("fime", {}).get("carreras_oficiales", []))

    # Detectar si se le atribuye una carrera externa de la UdeC a la FIME
    carrera_externa_detectada = next((c.capitalize() for c in otras_carreras if c in texto_lower), None)
    if carrera_externa_detectada:
        return {
            "es_falso": True,
            "categoria": "Veracidad / Información Falsa",
            "porcentaje": "98%",
            "texto_correcto": (
                f"{carrera_externa_detectada} no pertenece a la FIME. "
                f"Las carreras oficiales de la FIME son: {carreras_oficiales}."
            )
        }

    # Detectar mención genérica de carrera sin coincidencia oficial
    if "carrera" in texto_lower and not any(alias in texto_lower for alias in carreras_fime_aliases):
        return {
            "es_falso": True,
            "categoria": "Veracidad / Información Falsa",
            "porcentaje": "95%",
            "texto_correcto": f"Las carreras oficiales de la FIME son únicamente: {carreras_oficiales}."
        }

    return None


def validar_director_fime(texto_lower: str, base_hechos: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Regla pura: valida la dirección de la FIME."""
    es_contexto_director = "director" in texto_lower and ("fime" in texto_lower or "facultad" in texto_lower)
    if not es_contexto_director:
        return None

    director_actual = base_hechos.get("fime", {}).get("director_actual", "Dr. Walter Alexander Mata López")
    ex_directores = tuple(base_hechos.get("fime", {}).get("ex_directores", ["Víctor Castillo"]))

    if any(ex.lower() in texto_lower or "victor" in texto_lower or "castillo" in texto_lower for ex in ex_directores):
        return {
            "es_falso": True,
            "categoria": "Veracidad / Información Falsa",
            "porcentaje": "99%",
            "texto_correcto": f"Víctor Castillo es el exdirector. El director actual de la FIME es el {director_actual}."
        }

    return None


def validar_rector_udec(texto_lower: str, base_hechos: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Regla pura: valida el rectorado de la Universidad de Colima."""
    es_contexto_rector = "rector" in texto_lower and ("udec" in texto_lower or "colima" in texto_lower or "universidad" in texto_lower)
    if not es_contexto_rector:
        return None

    rector_actual = base_hechos.get("universidad_colima", {}).get("rector_actual", "Dr. Christian Jorge Torres Ortiz Zermeño")
    ex_rectores = tuple(base_hechos.get("universidad_colima", {}).get("ex_rectores_recientes", []))

    if any(ex.lower() in texto_lower for ex in ex_rectores):
        return {
            "es_falso": True,
            "categoria": "Veracidad / Información Falsa",
            "porcentaje": "98%",
            "texto_correcto": f"Esa persona es exrector. El rector actual de la Universidad de Colima es el {rector_actual}."
        }

    return None


def validar_campus_fime(texto_lower: str, base_hechos: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Regla pura: valida la ubicación del campus de la FIME."""
    es_contexto_ubicacion = any(kw in texto_lower for kw in ("campus", "ubicación", "ubicacion", "dónde está", "donde esta"))
    es_contexto_fime = "fime" in texto_lower or "facultad" in texto_lower or "mecánica" in texto_lower

    if not (es_contexto_ubicacion and es_contexto_fime):
        return None

    aliases_coqui = ("coqui", "coquimatlán", "coquimatlan")
    if not any(alias in texto_lower for alias in aliases_coqui):
        campus_fime = base_hechos.get("fime", {}).get("campus", "Campus Coquimatlán (Coqui)")
        return {
            "es_falso": True,
            "categoria": "Veracidad / Información Falsa",
            "porcentaje": "96%",
            "texto_correcto": f"La FIME se encuentra ubicada en el {campus_fime}."
        }

    return None


def validar_lema_udec(texto_lower: str, base_hechos: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Regla pura: valida el lema oficial de la Universidad de Colima."""
    es_contexto_lema = "lema" in texto_lower and ("udec" in texto_lower or "colima" in texto_lower or "universidad" in texto_lower)
    if not es_contexto_lema:
        return None

    lema_oficial = base_hechos.get("universidad_colima", {}).get("lema", "Estudia, Lucha, Trabaja")
    if "estudia, lucha, trabaja" not in texto_lower and "estudia lucha trabaja" not in texto_lower:
        return {
            "es_falso": True,
            "categoria": "Veracidad / Información Falsa",
            "porcentaje": "95%",
            "texto_correcto": f"El lema oficial de la Universidad de Colima es: '{lema_oficial}'."
        }

    return None


def obtener_validadores() -> Tuple[Callable[[str, Dict[str, Any]], Optional[Dict[str, Any]]], ...]:
    """Retorna una tupla inmutable con las funciones validadoras del sistema."""
    return (
        validar_carreras_fime,
        validar_director_fime,
        validar_rector_udec,
        validar_campus_fime,
        validar_lema_udec,
    )


def validar_hechos(texto: str, base_hechos: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Función orquestadora pura: evalúa el texto aplicando secuencialmente los validadores.
    
    Retorna el primer dictamen de inconsistencia fáctica encontrado o {'es_falso': False}.
    """
    datos = base_hechos if base_hechos is not None else cargar_hechos()
    texto_lower = texto.lower()
    validadores = obtener_validadores()

    for validador in validadores:
        resultado = validador(texto_lower, datos)
        if resultado is not None and resultado.get("es_falso"):
            return resultado

    return {"es_falso": False}


# Alias de compatibilidad hacia atrás
verificar_hecho = validar_hechos
