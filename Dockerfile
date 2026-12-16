FROM python:3.12 AS construcao

WORKDIR /app

COPY requirements.txt .
RUN mkdir -p /instalado && pip install --no-cache-dir --prefix=/instalado -r requirements.txt

FROM python:3.12-slim

WORKDIR /app

COPY --from=construcao /instalado /usr/local
COPY src ./src
COPY scripts/verifica_stack.py ./scripts/verifica_stack.py

ENV PYTHONPATH=/app/src

CMD ["uvicorn", "ams.api:app", "--host", "0.0.0.0", "--port", "8000"]
