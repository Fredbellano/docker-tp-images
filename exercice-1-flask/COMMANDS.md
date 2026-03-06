# COMMANDS.md

## Build de l'image
docker build -t tonusername/weather-api:1.0.0 .

## Lancer le conteneur
docker run -p 3000:3000 tonusername/weather-api:1.0.0

## Se connecter a Docker Hub
docker login

## Publier l'image
docker push tonusername/weather-api:1.0.0

## Creer le tag latest
docker tag tonusername/weather-api:1.0.0 tonusername/weather-api:latest

## Publier le tag latest
docker push tonusername/weather-api:latest