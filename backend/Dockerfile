# Dockerfile para Backend FastAPI (TrueShield)
FROM python:3.11-slim

# Evitar escritura de bytecode y habilitar salida de logs inmediata
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Instalar dependencias en capa cacheable
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código del backend y la base de hechos JSON
COPY . /app

# Puerto expuesto para Uvicorn
EXPOSE 8000

# Verificación de salud (Healthcheck)
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/').read()" || exit 1

# Comando de inicio del servidor ASGI
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
