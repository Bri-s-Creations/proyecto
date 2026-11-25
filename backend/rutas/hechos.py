"""
Router de Consulta de Hechos y Fuentes Verificadas para FastAPI.
"""

from typing import Any, Dict, List
from fastapi import APIRouter
from backend.repositorio.hechos_repo import cargar_base_hechos

router = APIRouter(prefix="/hechos", tags=["Hechos Verificados"])


@router.get("", response_model=Dict[str, Any])
@router.get("/", response_model=Dict[str, Any])
def consultar_base_hechos() -> Dict[str, Any]:
    """Retorna la base de conocimiento fáctico en formato estructurado JSON."""
    return cargar_base_hechos()


@router.get("/categorias", response_model=List[str])
def listar_categorias_hechos() -> List[str]:
    """Retorna las categorías temáticas cubiertas por el repositorio fáctico."""
    base = cargar_base_hechos()
    return list(base.keys())
