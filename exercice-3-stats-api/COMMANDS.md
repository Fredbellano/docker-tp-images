# ========================
# VERSION 1.0.0
# ========================

# Build de l'image
docker build -t ralleman974/stats-api:1.0.0 .

# Lancement du conteneur
docker run -d --name stats-api-v1 -p 5000:5000 ralleman974/stats-api:1.0.0

# Vérification
curl.exe -X POST "http://localhost:5000/api/stats" -H "Content-Type: application/json" -d '{\"numbers\":[1,2,3,4,5]}'

# Supprimer le container
docker rm -f stats-api-v1

# Push de l'image v1
docker login
docker push ralleman974/stats-api:1.0.0


# ========================
# VERSION 2.0.0
# ========================

# Build de l'image
docker build -t ralleman974/stats-api:2.0.0 .

# Lancement du conteneur
docker run -d --name stats-api-v2 -p 5000:5000 ralleman974/stats-api:2.0.0

# Vérification
curl.exe -X POST "http://localhost:5000/api/stats" -H "Content-Type: application/json" -d '{\"numbers\":[1,2,3,4,5]}'
curl.exe -X POST "http://localhost:5000/api/stats/median" -H "Content-Type: application/json" -d '{\"numbers\":[1,2,3,4,5]}'

# Comparer la taille des images
docker images ralleman974/stats-api

# Push de l'image v2
docker push ralleman974/stats-api:2.0.0

# mettre latest sur v2
docker tag ralleman974/stats-api:2.0.0 ralleman974/stats-api:latest

# Vérification latest
docker images ralleman974/stats-api


# Push de l'image latest
docker push ralleman974/stats-api:latest




- Quelle est la difference de taille entre `1.0.0` et `2.0.0` ?

La V2 est plus lègère que la V1, malgré l'ajout de fonctionnalité, grâce au multistage build.

- Pourquoi `pytest` ne doit pas rester dans l'image de production ?

Pytest sert uniquement a tester, il n'est d'aucune aide en production et augmente artificielement la taille.

- Comment recuperer explicitement la version `1.0.0` depuis Docker Hub ?

Docker pull ralleman974/stats-api:1.0.0