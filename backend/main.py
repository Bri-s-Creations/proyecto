"""
Servicio Web API TrueShield (FastAPI).

Implementado bajo principios de Programación Funcional:
- Funciones puras para detección de sesgos, generalizaciones y contradicciones.
- Separación estricta entre el núcleo lógico funcional y el shell HTTP (FastAPI).
- Ausencia de variables globales mutables o efectos secundarios.
- Enrutamiento modular desacoplado mediante routers únicos.
"""

from pathlib import Path
import sys
from typing import Dict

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
from backend.rutas.evaluacion import router as router_evaluacion
from backend.rutas.hechos import router as router_hechos

app = FastAPI(
    title="TrueShield API",
    description="Auditor funcional de textos: detección de sesgos, generalizaciones, falacias, contradicciones y verificación fáctica.",
    version="3.1.0"
)

# Permitir CORS para desarrollo local flexible
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar routers modulares únicos (sin duplicación de endpoints)
app.include_router(router_evaluacion)
app.include_router(router_hechos)


@app.get("/")
def estado_general() -> Dict[str, str]:
    """Ruta informativa sobre el estado del servicio."""
    return {
        "sistema": "TrueShield API",
        "estado": "operativo",
        "paradigma": "Programación Funcional",
        "version": "3.1.0",
        "documentacion": "/docs"
    }
