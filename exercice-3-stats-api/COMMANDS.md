docker build -t raiwli/stats-api:1.0.0 .

docker run --name stats-api -p 8080:8080 raiwli/stats-api:1.0.0

# tester :

Invoke-RestMethod -Uri "http://localhost:8080/api/stats" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"numbers":[1,2,3,4,5]}'

# push 

docker push raiwli/stats-api:1.0.0


# suite 

Ajouter la route suivante dans `app.py`:

```python
@app.route('/api/stats/median', methods=['POST'])
def calculate_median():
    data = sorted(request.json.get('numbers', []))
    n = len(data)

    if n == 0:
        return jsonify({'error': 'No data provided'}), 400

    if n % 2 == 0:
        median = (data[n//2 - 1] + data[n//2]) / 2
    else:
        median = data[n//2]

    return jsonify({'median': median})
```

Mettre a jour `requirements.txt`:

```txt
flask==3.0.0
numpy==1.26.0
pytest==7.4.0
```

# modif Dockerfile

'''
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --prefix=/install -r requirements.txt
COPY app.py .

FROM python:3.12-alpine AS runtime
WORKDIR /app
COPY --from=builder /install /usr/local
COPY --from=builder /app/app.py .
EXPOSE 5000
CMD ["python", "app.py"]
'''

# suite partie 2

docker build -t raiwli/stats-api:2.0.0 .

docker run --name stats-api -p 8080:8080 raiwli/stats-api:2.0.0

# tester :

Invoke-RestMethod -Uri "http://localhost:8080/api/stats" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"numbers":[1,2,3,4,5]}'

Invoke-RestMethod -Uri "http://localhost:8080/api/stats/median" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"numbers":[1,2,3,4,5]}'  

# push

docker push raiwli/stats-api:2.0.0

docker tag raiwli/stats-api:2.0.0 raiwli/stats-api:latest

docker push raiwli/stats-api:latest

# Question de reflexion 

1. 2.0.0 est plus petit de 8MB
2. Car c'est une dependance qui permet de verifier l'état et la sécurité du code par le biai de test. Il est donc necessaire lors du developpement en local, mais ne doit pas etre repris quand on pousse l'app
3. docker pull raiwli/stats-api:1.0.0