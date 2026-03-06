FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .

FROM python:3.12-alpine AS runtime
WORKDIR /app
COPY --from=builder /app/app.py /app/app.py
RUN pip install flask==3.0.0 numpy==1.26.0
EXPOSE 8080
CMD ["python", "app.py"]
