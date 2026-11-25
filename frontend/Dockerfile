# Dockerfile para Frontend Streamlit (TrueShield)
FROM python:3.11-slim

# Evitar escritura de bytecode y habilitar salida de logs inmediata
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Instalar dependencias en capa cacheable
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código del frontend
COPY . /app

# Puerto expuesto para Streamlit
EXPOSE 8501

# Verificación de salud nativa de Streamlit
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8501/_stcore/health').read()" || exit 1

# Comando de inicio de Streamlit en modo headless para contenedores
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.headless=true", "--browser.gatherUsageStats=false"]
