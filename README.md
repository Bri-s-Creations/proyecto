# 🛡️ TrueShield: Plataforma Funcional de Auditoría y Evaluación de Textos

**TrueShield** es una herramienta de auditoría analítica y evaluación crítica de textos desarrollada bajo los principios de la **Programación Funcional**. Su objetivo no es actuar como un chatbot generativo ni como un buscador convencional, sino analizar con rigor epistemológico cualquier texto proporcionado (ensayos, noticias, argumentos, publicaciones o respuestas generadas por inteligencia artificial) para identificar:

1. **Posibles sesgos:** de género, edad, condición socioeconómica y origen.
2. **Estereotipos:** asunciones preconcebidas sobre capacidades o roles rígidos.
3. **Generalizaciones apresuradas:** expresiones absolutistas universales (*"todos"*, *"nadie"*, *"siempre"*, *"nunca"*).
4. **Expresiones discriminatorias:** lenguaje denigrante o excluyente.
5. **Afirmaciones que necesitan verificación:** enunciados sustantivos carentes de fuentes primarias.
6. **Contradicciones:** tanto incompatibilidades lógicas internas como contradicciones con hechos verificados.
7. **Calidad argumentativa y falacias:** ataques personales (*ad hominem*), falsas dicotomías y pendientes resbaladizas.
8. **Información sin evidencia suficiente:** afirmaciones médicas o científicas extraordinarias no validadas.
9. **Fragmentos huérfanos de contexto:** métricas o porcentajes sin línea base comparativa.
10. **Diferenciación epistémica:** distinción clara entre opiniones subjetivas y aserciones fácticas objetivas.

---

## 🎨 Identidad Visual y Diseño
La interfaz de usuario está construida **exclusivamente con componentes nativos de Streamlit**, respetando una paleta tecnológica y profesional definida en `.streamlit/config.toml`:
- **Fondo principal:** `#191326` (Morado oscuro elegante)
- **Fondo secundario / Paneles:** `#54278F` (Morado profundo)
- **Acento tecnológico primario:** `#8B5CF6` (Violeta tecnológico)
- **Texto y destacados contrastantes:** `#F9A8D4` / `#C4B5FD` (Rosa claro y lavanda)
- **100% en español:** Toda la interfaz, navegación, botones, alertas y diagnósticos utilizan expresiones naturales en español (sin términos en inglés como "Dashboard", "Settings", "Submit", "Loading" o "Results").

---

## 🧩 Principios de Programación Funcional
TrueShield implementa un núcleo analítico basado en las mejores prácticas del paradigma funcional en Python:
- **Funciones Puras y Determinismo:** Las funciones de evaluación no producen efectos secundarios ni dependen de variables globales mutables; para una misma entrada, devuelven siempre idéntico resultado.
- **Inmutabilidad de Datos:** Uso de `dataclasses(frozen=True)`, tuplas inmutables y esquemas `Pydantic` estrictos.
- **Separación de Núcleo e Interfaz (Pure Core / Imperative Shell):** La lógica de auditoría está totalmente desacoplada de los adaptadores HTTP (FastAPI) y de la interfaz gráfica (Streamlit).
- **Composición y Transformación Declarativa:** Uso de transformaciones funcionales, filtrado declarativo y *Structural Pattern Matching* (`match...case`) de Python 3.10+ para clasificar el dictamen del semáforo.

---

## 🚦 Semáforo Epistemológico y Humildad Analítica
TrueShield implementa un semáforo visual acompañado siempre de explicaciones detalladas:
- 🟢 **Verde:** No se hallaron inconsistencias fácticas, sesgos ni problemas argumentativos relevantes con los métodos analíticos disponibles.  
  *(Nota epistemológica fundamental: esto no certifica científicamente que todo el texto sea verdadero de forma absoluta para hechos no contemplados en la base local).*
- 🟡 **Amarillo:** Se identificaron afirmaciones que requieren contexto, evidencia adicional, o que contienen generalizaciones apresuradas u opiniones subjetivas que conviene matizar.
- 🔴 **Rojo:** Se detectaron contradicciones importantes frente a hechos verificados, inconsistencias lógicas internas o sesgos discriminatorios severos.

> **Regla de Oro Epistémica:** Una afirmación desconocida **nunca** se clasifica como falsa solo porque no aparezca en la base de datos `hechos.json`. Tampoco se inventan porcentajes de confianza ficticios.

---

## 📁 Organización del Proyecto

```text
Programación funcional/
├── .streamlit/
│   └── config.toml                # Paleta morada y rosa nativa de Streamlit
├── backend/
│   ├── main.py                    # Servidor principal FastAPI y resolución de rutas
│   ├── hechos.py                  # Adaptador de compatibilidad fáctica
│   ├── hechos.json                # Base fáctica institucional y general
│   ├── datos/
│   │   └── hechos.json            # Base canónica de conocimiento estructurado
│   ├── evaluadores/               # Módulos analíticos funcionales puros
│   │   ├── __init__.py
│   │   ├── segmentador.py         # Segmentación de texto en proposiciones
│   │   ├── sesgos.py              # Sesgo de género, edad, socioeconómico
│   │   ├── generalizaciones.py    # Generalizaciones universales apresuradas
│   │   ├── opiniones.py           # Detección de juicios subjetivos
│   │   ├── evidencia.py           # Requisitos de evidencia y contexto
│   │   ├── argumentos.py          # Falacias lógicas y contradicciones internas
│   │   └── hechos.py              # Contrastación fáctica con hechos verificados
│   ├── repositorio/
│   │   ├── __init__.py
│   │   └── hechos_repo.py         # Carga inmutable y cacheada de hechos (lru_cache)
│   ├── rutas/                     # Enrutadores modulares de la API
│   │   ├── __init__.py
│   │   ├── evaluacion.py          # Endpoint POST /evaluar y GET /estado
│   │   └── hechos.py              # Endpoint GET /hechos y GET /hechos/categorias
│   └── servicios/
│       ├── __init__.py
│       └── auditor.py             # Orquestador del pipeline funcional de auditoría
├── frontend/
│   ├── app.py                     # Punto de entrada de la interfaz Streamlit
│   ├── componentes/               # Componentes nativos modulares
│   │   ├── __init__.py
│   │   ├── navegacion.py          # Barra lateral de navegación en español
│   │   ├── formulario.py          # Formulario con botón de limpiar garantizado
│   │   └── tarjetas.py            # Semáforo, métricas y expanders nativos
│   └── paginas/                   # Las 5 vistas de la aplicación
│       ├── __init__.py
│       ├── inicio.py              # Portada, propósito y funcionamiento
│       ├── analisis.py            # Formulario de análisis y selector de casos
│       ├── resultados.py          # Diagnóstico detallado, pestañas y recomendaciones
│       ├── historial.py           # Registro de auditorías de la sesión y botón de limpieza
│       └── acerca.py              # Fundamentos funcionales y alcances
├── filtro_ia/
│   ├── __init__.py
│   ├── modelos/
│   │   ├── __init__.py
│   │   └── esquemas.py            # Esquemas Pydantic inmutables (Solicitud, Respuesta, Observaciones)
│   └── logica/
│       ├── __init__.py
│       ├── datos.py               # Modelos de dominio algebraicos inmutables
│       └── evaluador.py           # Evaluador declarativo con pattern matching
├── pruebas/                       # Suite de pruebas automatizadas
│   ├── __init__.py
│   ├── test_10_casos_obligatorios.py # Las 10 pruebas requeridas + humildad epistémica
│   ├── test_api.py                # Pruebas de integración HTTP sobre endpoints FastAPI
│   └── validar_en_vivo.py         # Script de verificación en vivo sobre HTTP
├── docs/                          # Documentación institucional y bitácora
│   ├── AGENTS.md                  # Reglas del asistente
│   └── bitacora_de_estudio.md     # Bitácora continua de estudio y metacognición
├── requirements.txt               # Dependencias consolidadas del proyecto
├── docker-compose.yml             # Orquestador Docker (opcional, no requerido en local)
├── .gitignore                     # Exclusiones de Git
└── README.md                      # Manual completo y especificación
```

---

## 🛠️ Tecnologías Utilizadas
- **Python 3.10+** (probado y compatible con Python 3.11, 3.12, 3.13 y 3.14).
- **FastAPI:** Servidor backend asíncrono y desacoplado.
- **Uvicorn:** Servidor ASGI para ejecución de la API.
- **Streamlit:** Interfaz web interactiva construida exclusivamente con widgets nativos.
- **Pydantic:** Validación estricta y tipado estático de datos.
- **Requests / HTTPX:** Comunicación HTTP cliente-servidor.
- **Pytest:** Suite de pruebas automatizadas unitarias y de integración.

---

## 💻 Instalación y Ejecución en Windows (VS Code)

No se requiere Docker ni WSL2. La aplicación se ejecuta de forma nativa directamente desde dos terminales en Visual Studio Code.

### Paso 1: Instalar dependencias
Abra una terminal de PowerShell en la raíz del proyecto y ejecute:
```powershell
python -m pip install -r requirements.txt
```

---

### Paso 2: Ejecutar el Backend (Terminal 1)
En la **Terminal 1**, inicie el servidor de FastAPI:
```powershell
python -m uvicorn backend.main:app --reload --port 8000
```
El backend quedará operativo en `http://127.0.0.1:8000`. Puede consultar la documentación interactiva en `http://127.0.0.1:8000/docs`.

---

### Paso 3: Ejecutar la Interfaz de Usuario (Terminal 2)
Abra una segunda terminal en Visual Studio Code (**Terminal 2**) y ejecute:
```powershell
streamlit run frontend/app.py
```
La interfaz de TrueShield se abrirá automáticamente en su navegador web en `http://localhost:8501`.

---

## 🧪 Ejecución de Pruebas Automatizadas

Para ejecutar la suite completa de pruebas unitarias y de integración, ejecute en la terminal:
```powershell
python -m pytest pruebas -v
```

Para ejecutar el script de verificación en vivo contra el servidor HTTP en ejecución:
```powershell
python pruebas/validar_en_vivo.py
```

### Casos de prueba validados:
1. **Texto neutral:** Afirmación estándar verificada favorablemente (`Verde`).
2. **Generalización apresurada:** Detección de absolutos tipo *"todos los políticos siempre mienten"* (`Amarillo`).
3. **Estereotipo de género:** Detección de sesgo limitante hacia la mujer en ingeniería (`Rojo`).
4. **Afirmación sin evidencia:** Detección de reclamo pseudoterapéutico carente de aval clínico (`Amarillo` / `Rojo`).
5. **Afirmación contradicha por datos:** Rectificación sobre autoridades y carreras oficiales de la FIME (`Rojo`).
6. **Opinión personal:** Identificación de juicios subjetivos en primera persona (`Amarillo`).
7. **Contradicción interna:** Detección de enunciados incompatibles en el mismo párrafo (`Rojo`).
8. **Texto que requiere contexto:** Detección de métricas numéricas aisladas sin línea base (`Amarillo`).
9. **Ciencia y tecnología:** Cotejo fáctico positivo sobre la creación e historia de Python (`Verde`).
10. **Universidad de Colima:** Cotejo fáctico positivo sobre el lema oficial y titular de la rectoría (`Verde`).
11. **Humildad epistémica:** Verificación de que una afirmación ajena a la base fáctica **no** se clasifique falsamente como errónea (`Verde`).

---

## 🧭 Secciones de la Aplicación

1. **Panel principal:** Descripción del propósito, resumen de capacidades analíticas y acceso directo a la auditoría.
2. **Analizar texto:** Área amplia de captura, cargador de ejemplos preconfigurados, validación contra campos vacíos y botones funcionales de análisis y limpieza inmediata.
3. **Resultados del análisis:** Semáforo visual con métricas cuantitativas, lista clasificada de observaciones con explicaciones epistemológicas, evidencia fáctica, fuentes consultadas y recomendaciones de mejora.
4. **Historial de análisis:** Registro temporal de los análisis de la sesión con posibilidad de recargar cualquier diagnóstico y botón para limpiar el historial.
5. **Acerca de TrueShield:** Fundamentación teórica en programación funcional, directrices éticas, alcances temáticos y aclaración de limitaciones epistémicas.

---

## ⚠️ Limitaciones y Servicios Externos
- **Evaluación Fáctica Local:** La verificación de datos fácticos opera sobre el repositorio local estructurado en `backend/datos/hechos.json`. Si una afirmación no se encuentra en dicha base, el sistema mantiene una postura de **humildad epistémica** y no la declara falsa arbitrariamente.
- **Servicios Externos Opcionales:** TrueShield está diseñado para funcionar de manera 100% autónoma y offline sin requerir claves API ni servicios de pago. La integración de APIs de LLM externas es estrictamente opcional y, en su ausencia, el sistema realiza la auditoría completa mediante sus evaluadores funcionales deterministas.
