FROM python:3.12 AS construcao

WORKDIR /app

COPY requirements.txt .
RUN mkdir -p /instalado && pip install --no-cache-dir --prefix=/instalado -r requirements.txt

FROM python:3.12-slim

WORKDIR /app

COPY --from=construcao /instalado /usr/local
COPY src ./src
COPY api ./api
COPY servidor.py .
COPY scripts/ ./scripts/
ENV PYTHONPATH=/app/src \
    PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["python", "servidor.py"]
