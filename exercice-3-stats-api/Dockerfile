FROM python:3.12-slim AS builder

WORKDIR /app

COPY requirements.txt ./
RUN pip install --prefix=/requirements -r requirements.txt

FROM python:3.12-alpine AS runtime

WORKDIR /app

COPY app.py .
COPY --from=builder /requirements /usr/local

EXPOSE 8080

CMD ["python", "app.py"]