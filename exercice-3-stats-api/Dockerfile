# Builder
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --prefix=/install -r requirements.txt

# Runtime
FROM python:3.12-alpine
WORKDIR /app

COPY --from=builder /install /usr/local
COPY app.py .

EXPOSE 8080
CMD ["python", "app.py"]