# Build et Tag
docker build -t lxquaver/stats-api:1.0.0 -f Dockerfile .

# Run le container
docker run -d -p 8080:8080 --name stats-api-v1 lxquaver/stats-api:1.0.0


# Test API (je n'arrivais pas à utiliser curl pour tester)
$body = @{ numbers = @(1, 2, 3, 4, 5) } | ConvertTo-Json
Invoke-RestMethod -Uri "http://localhost:8080/api/stats" -Method Post -Body $body -ContentType "application/json"

# Publication
docker push lxquaver/stats-api:1.0.0

# avant la 2.0.0, j'ai renommé l'ancien fichier Dockerfile en Dockerfile.v1
# Build
docker build -t lxquaver/stats-api:2.0.0 -f Dockerfile .

# application tag latest
docker tag lxquaver/stats-api:2.0.0 lxquaver/stats-api:latest

# test de la 2.0.0 (median)
$body = @{ numbers = @(1, 2, 3, 4, 5) } | ConvertTo-Json
>> Invoke-RestMethod -Uri "http://localhost:8080/api/stats/median" -Method Post -Body $body -ContentType "application/json"

# Publication 
docker push lxquaver/stats-api:2.0.0
docker push lxquaver/stats-api:latest

# Vérification de la présence des 3 images
docker images lxquaver/stats-api

# Questions de reflexion

- Quelle est la difference de taille entre `1.0.0` et `2.0.0` ?
La différence des images est d'environ 15 Mo
- Pourquoi `pytest` ne doit pas rester dans l'image de production ?
Car pytest est un outil de développement, il augmente inutilement la taille de l'image 
- Comment recuperer explicitement la version `1.0.0` depuis Docker Hub ?
il faut faire docker pull lxquaver/stats-api:1.0.0