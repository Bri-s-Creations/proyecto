"""
Servicio Web API TrueShield (FastAPI).

Implementado bajo principios de Programación Funcional:
- Funciones puras para detección de sesgos, generalizaciones y contradicciones.
- Separación estricta entre el núcleo lógico funcional y el shell HTTP (FastAPI).
- Ausencia de variables globales mutables o efectos secundarios.
- Enrutamiento modular desacoplado.
"""

from pathlib import Path
import sys
from typing import Any, Dict

# Configurar resolución de rutas tanto para ejecución desde la raíz como desde /backend
def _configurar_resolucion_rutas() -> None:
    directorio_backend = Path(__file__).resolve().parent
    directorio_raiz = directorio_backend.parent

    for ruta in (str(directorio_raiz), str(directorio_backend)):
        if ruta not in sys.path:
            sys.path.insert(0, ruta)

_configurar_resolucion_rutas()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from filtro_ia.modelos.esquemas import RespuestaAuditoria, SolicitudAuditoria
from backend.repositorio.hechos_repo import cargar_base_hechos
from backend.rutas.evaluacion import router as router_evaluacion
from backend.rutas.hechos import router as router_hechos
from backend.servicios.auditor import auditar_texto

app = FastAPI(
    title="TrueShield API",
    description="Auditor funcional de textos: detección de sesgos, generalizaciones, falacias, contradicciones y verificación fáctica.",
    version="3.0.0"
)

# Permitir CORS para desarrollo local flexible
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers modulares
app.include_router(router_evaluacion)
app.include_router(router_hechos)


@app.get("/")
def estado_general() -> Dict[str, str]:
    """Ruta informativa sobre el estado del servicio."""
    return {
        "sistema": "TrueShield API",
        "estado": "operativo",
        "paradigma": "Programación Funcional",
        "version": "3.0.0",
        "documentacion": "/docs"
    }


# Endpoints directos en la raíz para máxima compatibilidad con clientes existentes
@app.post("/evaluar", response_model=RespuestaAuditoria)
def evaluar_raiz(solicitud: SolicitudAuditoria) -> Dict[str, Any]:
    """Endpoint directo en raíz para auditar textos."""
    base_hechos = cargar_base_hechos()
    resultado = auditar_texto(solicitud.texto, base_hechos)
    respuesta_dict = resultado.model_dump()

    primera_obs = resultado.observaciones[0] if resultado.observaciones else None
    respuesta_dict["categoria"] = primera_obs.tipo if primera_obs else "Ninguno"
    respuesta_dict["nivel_sesgo"] = (
        "95%" if resultado.semaforo.value == "rojo"
        else "50%" if resultado.semaforo.value == "amarillo"
        else "0%"
    )
    respuesta_dict["texto_corregido"] = resultado.texto_propuesto

    return respuesta_dict


@app.get("/hechos")
def consultar_hechos_raiz() -> Dict[str, Any]:
    """Endpoint directo en raíz para consultar hechos."""
    return cargar_base_hechos()
