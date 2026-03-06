FROM python:3.12-slim AS builder

WORKDIR /app

COPY requirements.txt .
RUN python -m venv /venv && \
    /venv/bin/pip install --no-cache-dir -r requirements.txt

FROM python:3.12-alpine AS runtime

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY --from=builder /venv /venv
COPY app.py .

EXPOSE 8080

CMD ["/venv/bin/python", "app.py"]
