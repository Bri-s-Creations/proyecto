"""
Router de Auditoría y Evaluación Textual para FastAPI.
"""

from typing import Any, Dict
from fastapi import APIRouter
from filtro_ia.modelos.esquemas import RespuestaAuditoria, SolicitudAuditoria
from backend.repositorio.hechos_repo import cargar_base_hechos
from backend.servicios.auditor import auditar_texto

router = APIRouter(tags=["Auditoría"])


@router.post("/evaluar", response_model=RespuestaAuditoria)
def evaluar_texto_endpoint(solicitud: SolicitudAuditoria) -> Dict[str, Any]:
    """
    Endpoint principal de auditoría textual.
    Procesa el texto mediante el pipeline funcional puro y retorna el diagnóstico completo.
    Incluye compatibilidad hacia atrás con campos heredados (categoria, nivel_sesgo, texto_corregido).
    """
    base_hechos = cargar_base_hechos()
    resultado = auditar_texto(solicitud.texto, base_hechos)

    # Convertir a diccionario e inyectar claves de retrocompatibilidad
    respuesta_dict = resultado.model_dump()

    # Campos de compatibilidad hacia atrás para clientes anteriores
    primera_obs = resultado.observaciones[0] if resultado.observaciones else None
    respuesta_dict["categoria"] = primera_obs.tipo if primera_obs else "Ninguno"
    respuesta_dict["nivel_sesgo"] = (
        "95%" if resultado.semaforo.value == "rojo"
        else "50%" if resultado.semaforo.value == "amarillo"
        else "0%"
    )
    respuesta_dict["texto_corregido"] = resultado.texto_propuesto

    return respuesta_dict


@router.get("/estado")
def estado_servicio() -> Dict[str, str]:
    """Verifica el estado operativo del backend de TrueShield."""
    return {
        "sistema": "TrueShield API",
        "estado": "operativo",
        "paradigma": "Programación Funcional",
        "version": "3.0.0",
        "idioma": "Español"
    }
