# COMMANDS.md

## Construire l'image avec le tag 1.0.0
docker build -t abd3l0506/weather-api:1.0.0 .

--------------------------------------------------

## Lancer l'application en local
docker run -p 3000:3000 abd3l0506/weather-api:1.0.0

--------------------------------------------------

## Se connecter a Docker Hub
docker login

--------------------------------------------------

## Publier l'image
docker push abd3l0506/weather-api:1.0.0

--------------------------------------------------

## Creer le tag latest
docker tag abd3l0506/weather-api:1.0.0 abd3l0506/weather-api:latest

--------------------------------------------------

## Publier le tag latest
docker push abd3l0506/weather-api:latest