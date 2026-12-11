FROM python:3.14.4-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt ./
ARG PIP_FIND_LINKS
ARG PIP_NO_INDEX
RUN python -m pip install --no-cache-dir --timeout 30 --resume-retries 6 -r requirements.txt \
    && python -m pip check

COPY servicio/ servicio/
COPY src/casos_recuperacion.py src/

RUN useradd --no-create-home --uid 10001 laboratorio
USER laboratorio

EXPOSE 8000
HEALTHCHECK --interval=5s --timeout=3s --start-period=5s --retries=3 \
    CMD ["python", "-c", "from urllib.request import urlopen; urlopen('http://127.0.0.1:8000/salud', timeout=2).close()"]
CMD ["python", "-m", "uvicorn", "servicio.main:app", "--host", "0.0.0.0", "--port", "8000"]
