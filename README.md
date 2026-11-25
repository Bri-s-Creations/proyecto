# 🛡️ Filtro de IA: Corrección de Alucinaciones y Escaneo Ético

Sistema funcional en Python diseñado para interceptar, auditar y corregir respuestas generadas por Modelos de Lenguaje (LLMs) antes de su entrega al usuario final, garantizando veracidad fáctica y mitigación de sesgos o contenidos no deseados.

---

## 📖 Overview

El proyecto implementa un **middleware de validación y autocorrección** aplicando los fundamentos de la **Programación Funcional**:
- **Inmutabilidad:** Modelado de dominio robusto con `dataclasses(frozen=True)` y colecciones inmutables (`tuple`).
- **Funciones Puras & Transparencia Referencial:** Procesamiento determinista sin efectos secundarios en la lógica de contrastación y evaluación.
- **Decisión Declarativa:** Flujo de clasificación mediante *Pattern Matching* (`match-case`) para determinar estados: `APROBADO`, `CORREGIBLE` o `BLOQUEADO`.
- **Base de Verificación (Ground Truth):** Módulo desacoplado con hechos fidedignos para contrastar aserciones extraídas de las respuestas.

---

## 📁 Estructura del Proyecto

```text
Programación funcional/
├── .agents/                          # Configuración de reglas y skills del asistente
│   ├── rules/
│   │   └── bitacora_estudio.md       # Regla modular para bitácora
│   └── skills/
│       └── bitacora-estudio/
│           └── SKILL.md              # Skill de tracking de aprendizaje
├── backend/                          # Servicios del Backend (FastAPI)
│   ├── Dockerfile                    # Contenedor para la API de FastAPI
│   ├── requirements.txt              # Dependencias del backend (fastapi, uvicorn, pydantic)
│   ├── main.py                       # Servidor y API REST (/evaluar)
│   ├── hechos.py                     # Motor de verificación fáctica funcional
│   └── hechos.json                   # Base de datos externa de hechos verificados (Ground Truth)
├── frontend/                         # Aplicación de Interfaz de Usuario (Streamlit)
│   ├── Dockerfile                    # Contenedor para la UI de Streamlit
│   ├── requirements.txt              # Dependencias del frontend (streamlit, requests)
│   └── app.py                        # UI interactiva y cliente HTTP de TrueShield
├── filtro_ia/                        # Paquete principal del filtro funcional
│   ├── __init__.py                   # Interfaz pública del paquete
│   └── logica/                       # Lógica pura del sistema
│       ├── __init__.py               # Marcador limpio de subpaquete
│       ├── datos.py                  # Modelos de dominio inmutables (Asercion, DictamenFinal, etc.)
│       └── evaluador.py              # Motor funcional de evaluación y pattern matching
├── docs/                             # Documentación centralizada y material de soporte
│   ├── AGENTS.md                     # Reglas obligatorias de asistencia y bitácora
│   ├── bitacora_de_estudio.md        # Registro cronológico del progreso y metacognición
│   ├── Correccion_de_Alucinaciones.md# Especificación conceptual y técnica del proyecto
│   ├── guia_semanal_unidad1.md       # Guía de estudio y ejercicios de la Unidad I
│   ├── planeacion-docente.md         # Planeación del curso de Programación Funcional
│   ├── Corrección de Alucinaciones en Modelos de Lenguaje.docx
│   └── MATA LOPEZ WALTER ALEXANDER - PROGRAMACIÃ_N FUNCIONAL.pdf
├── docker-compose.yml                # Orquestador multi-servicio (Backend + Frontend)
├── .gitignore                        # Reglas de exclusión de Git
└── README.md                         # Descripción general y mapa de la arquitectura
```

---

## 🚀 Ejecución de Servicios

### Opción A: Despliegue con Docker Compose (Recomendado)
Desde la raíz del proyecto, ejecuta:
```bash
docker compose up --build
```
Esto construirá y levantará ambos contenedores en una red bridge aislada:
- **Backend (FastAPI):** `http://localhost:8000` (Docs interactivos en `/docs`)
- **Frontend (Streamlit):** `http://localhost:8501`

Para detener los servicios:
```bash
docker compose down
```

### Opción B: Ejecución Local Manual

#### 1. Backend (FastAPI / Uvicorn)
Desde el directorio `/backend`:
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
El servidor quedará disponible en `http://127.0.0.1:8000`.

#### 2. Frontend (Streamlit)
Desde el directorio `/frontend`:
```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```
La interfaz se abrirá automáticamente en tu navegador web (por defecto en `http://localhost:8501`).

---

## 🎓 Contexto Académico
- **Materia:** Programación Funcional
- **Institución:** Facultad de Ingeniería Mecánica y Eléctrica (FIME), Universidad de Colima
- **Profesor:** Dr. Walter Alexander Mata López
- **Semestre:** 3er Semestre (2026B)
