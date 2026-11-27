"""
Esquemas de datos Pydantic para TrueShield.

Define las estructuras para validación estricta de solicitudes y respuestas
en la API de auditoría textual.
"""

from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class SemaforoEnum(str, Enum):
    """Niveles del semáforo visual de evaluación de TrueShield."""
    VERDE = "verde"
    AMARILLO = "amarillo"
    ROJO = "rojo"


class TipoObservacionEnum(str, Enum):
    """Categorías formales de hallazgos durante la auditoría textual."""
    SESGO_GENERO = "Sesgo de Género"
    SESGO_EDAD = "Sesgo de Edad"
    SESGO_SOCIOECONOMICO = "Sesgo Socioeconómico"
    DISCRIMINACION = "Expresión Discriminatoria"
    GENERALIZACION = "Generalización Apresurada"
    FALACIA = "Posible Falacia Argumentativa"
    CONTRADICCION_INTERNA = "Contradicción Interna"
    CONTRADICCION_FACTICA = "Contradicción con Hechos Verificados"
    REQUIERE_EVIDENCIA = "Afirmación sin Evidencia Suficiente"
    REQUIERE_CONTEXTO = "Fragmento que Requiere Contexto"
    OPINION_PERSONAL = "Opinión Personal"
    INFORMACION_RESPALDADA = "Información Respaldada"
    NEUTRAL_VERIFICADO = "Contenido Verificado / Neutral"


class ObservacionDetalle(BaseModel):
    """Detalle exhaustivo e inmutable de un hallazgo identificado en el texto."""
    fragmento: str = Field(..., description="Fragmento o enunciado analizado")
    tipo: str = Field(..., description="Categoría formal de la observación")
    nivel_severidad: str = Field(..., description="Nivel de severidad: Informativa, Baja, Media, Alta o Crítica")
    explicacion: str = Field(..., description="Explicación clara de por qué se señala este fragmento")
    motivo: str = Field(..., description="Criterio epistemológico o heurístico que activó la regla")
    evidencia: str = Field(default="", description="Datos contrastados, fuentes o fundamento disponible")
    fuentes: List[str] = Field(default_factory=list, description="Lista de fuentes oficiales o científicas consultadas")
    sugerencia: str = Field(default="", description="Propuesta constructiva para corregir o matizar el fragmento")
    institucion_o_autor: Optional[str] = Field(default=None, description="Institución u organismo emisor de la fuente confiable")
    titulo_documento: Optional[str] = Field(default=None, description="Título formal del documento o registro consultado")


class ResumenEvaluacion(BaseModel):
    """Métricas cuantitativas de la auditoría."""
    total_observaciones: int = 0
    total_alertas_rojas: int = 0
    total_alertas_amarillas: int = 0
    total_respaldadas: int = 0
    total_sesgos: int = 0
    total_dudosas: int = 0
    total_razonamiento: int = 0
    total_fuentes: int = 0


class SolicitudAuditoria(BaseModel):
    """Esquema de entrada para solicitar la auditoría de un texto."""
    texto: str = Field(..., min_length=1, description="Texto o fragmento a evaluar")


class RespuestaAuditoria(BaseModel):
    """Dictamen completo y detallado emitido por TrueShield."""
    semaforo: SemaforoEnum = Field(..., description="Color del semáforo: verde, amarillo o rojo")
    resumen_general: str = Field(..., description="Diagnóstico general redactado en lenguaje natural")
    explicacion_semaforo: str = Field(..., description="Motivo por el cual se asignó el color del semáforo")
    observaciones: List[ObservacionDetalle] = Field(default_factory=list, description="Lista de hallazgos clasificados")
    recomendaciones: List[str] = Field(default_factory=list, description="Recomendaciones para mejorar el texto")
    texto_original: str = Field(..., description="Texto original proporcionado")
    texto_propuesto: str = Field(default="", description="Texto con propuestas de corrección o matices")
    resumen_metricas: ResumenEvaluacion = Field(default_factory=ResumenEvaluacion, description="Métricas de la auditoría")
