# Asisten hitung suara: STT (faster-whisper) -> agent LangGraph + tools -> TTS (Piper), CPU
# Agent butuh LLM_* env:  docker run -p 8501:8501 --env-file .env abdurraghib/asisten-hitung-suara
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    HF_HOME=/models \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

RUN useradd -m -u 1000 app && mkdir -p /models /app && chown app:app /models /app
WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

USER app
# Model dibenamkan di image (~600 MB: Whisper small int8 + 2 suara Piper) supaya langsung jalan offline
COPY --chown=app:app speech.py .
RUN python -c "import speech; speech.download_models()"
ENV HF_HUB_OFFLINE=1

COPY --chown=app:app agent.py cli.py app.py ./
COPY --chown=app:app samples/ samples/

EXPOSE 8501
HEALTHCHECK --interval=30s --timeout=5s --start-period=30s \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8501/_stcore/health')"

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501"]
