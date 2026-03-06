# Première version avec endpoint api/stats
docker build -t matgsp/stats-api:1.0.0 .

docker run --name stats-api -p 8080:8080 -d matgsp/stats-api:1.0.0


# tester

Invoke-RestMethod -Method Post `
-Uri "http://localhost:5000/api/stats" `
-ContentType "application/json" `
-Body '{"numbers":[1,2,3,4,5]}'

--> average : 3,0
count   : 5
max     : 5
min     : 1
sum     : 15


# push la v1

docker push matgsp/stats-api:1.0.0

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

# on build et run la v2

docker build -t matgsp/stats-api:2.0.0 .
docker run -p 5000:5000 mat-gsp/stats-api:2.0.0

# on test avec stats

Invoke-RestMethod -Method Post -Uri "http://localhost:5000/api/stats" -ContentType "application/json" -Body '{"numbers":[1,2,3,4,5]}'

average : 3,0
count   : 5
max     : 5
min     : 1
sum     : 15

# puis median

Invoke-RestMethod -Method Post -Uri "http://localhost:5000/api/stats/median" -ContentType "application/json" -Body '{"numbers":[1,2,3,4,5]}'



median
------
     3


# on push 

docker push matgsp/stats-api:2.0.0

docker tag matgsp/stats-api:2.0.0 matgsp/stats-api:latest

docker push matgsp/stats-api:latest

# Question de reflexion 

1. 2.0.0 est plus petit de 8MB
2. Car c'est une dependance qui permet de verifier l'état et la sécurité du code par le biai de test. Il est donc necessaire lors du developpement en local, mais ne doit pas etre repris quand on pousse l'app
3. docker pull raiwli/stats-api:1.0.0