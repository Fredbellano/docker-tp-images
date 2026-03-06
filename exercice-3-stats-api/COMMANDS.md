docker build -t nerollf/stats-api:1.0.0 .
docker run -d -p 5000:5000 nerollf/stats-api:1.0.0

docker login
docker push nerollf/stats-api:1.0.0

docker build -t nerollf/stats-api:2.0.0 .
docker run -d -p 5000:5000 nerollf/stats-api:2.0.0

docker login 

docker push nerollf/stats-api:2.0.0

docker tag nerollf/stats-api:2.0.0 nerollf/stats-api:latest
docker push nerollf/stats-api:latest

 Quelle est la difference de taille entre 1.0.0 et 2.0.0 ?
Grace a l'utilisation dans build multistage

- Pourquoi pytest ne doit pas rester dans l'image de production ?
Pour éviter les dépendances non nécessaires

- Comment recuperer explicitement la version 1.0.0 depuis Docker Hub ?
Grace au tag lors du pull