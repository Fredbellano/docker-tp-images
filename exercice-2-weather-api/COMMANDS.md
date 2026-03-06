docker build -t nerollf/weather-api:1.0.0 .

docker run -d -p 3000:3000 nerollf/weather-api:1.0.0

docker login

docker tag nerollf/weather-api:1.0.0 nerollf/weather-api:latest

docker push nerollf/weather-api:1.0.0
docker push nerollf/weather-api:latest

- Pourquoi copier package.json avant le reste du code ?
Pour l'avoir en cache et permet ainsi d'optimiser l'image

- Quelle difference de taille entre node:18 et node:18-alpine ?
La alpine ne prend pas toutes les dépendances inutiles mais que le nécessaires elle est 2x plus petite

- A quoi sert le tag latest ?
Pour avoir la dernière version de l'image