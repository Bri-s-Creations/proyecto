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
def evaluar_texto_endpoint(solicitud: SolicitudAuditoria) -> RespuestaAuditoria:
    """
    Endpoint principal de auditoría textual.
    Procesa el texto mediante el pipeline funcional puro y retorna el diagnóstico completo
    sin porcentajes de confianza inventados.
    """
    base_hechos = cargar_base_hechos()
    return auditar_texto(solicitud.texto, base_hechos)


@router.get("/estado")
def estado_servicio() -> Dict[str, str]:
    """Verifica el estado operativo del backend de TrueShield."""
    return {
        "sistema": "TrueShield API",
        "estado": "operativo",
        "paradigma": "Programación Funcional",
        "version": "3.1.0",
        "idioma": "Español"
    }
