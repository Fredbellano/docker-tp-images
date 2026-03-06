# Construire l'image

docker build -t matgsp/weather-api:1.0.0 .


# Tester localement l'application

docker run --name wather-api -p 3000:3000 -d matgsp/weather-api:1.0.0

# Tester endpoint meteo sur `/api/weather/paris`

curl http://localhost:3000/api/weather/paris

# Tester endpoint santé sur `/health`

curl http://localhost:3000/health

# Publier une image sur DockerHub

docker login

docker push matgsp/weather-api:1.0.0

# Créer le tag lastest puis push le tag

docker tag matsp/weather-api:1.0.0 matgsp/weather-api:lastest

docker push matgsp/weather-api:latest

# Verifier que le repository Docker Hub est public et contient bien les deux tags


https://hub.docker.com/repository/docker/matgsp/weather-api/general

https://hub.docker.com/r/matgsp/weather-api/tags

## Questions de reflexion

- Pourquoi copier `package.json` avant le reste du code ?

    Pas besoin de relancer npm si le code change 

- Quelle difference de taille entre `node:18` et `node:18-alpine` ?

    le node alpine est une version minimale donc plus légère

- A quoi sert le tag `latest` ?

    quand aucun tag n'est utilisé, docker utilise le tag latest
    Il sert a préciser la version la plus récente