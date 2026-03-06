# Commandes - Exercice 2

## Build de l'image

```bash
docker build -t sarcraft/weather-api:1.0.0 .
```

## Tester l'application localement

```bash
docker run -d -p 3000:3000 sarcraft/weather-api:1.0.0
```

```bash
curl http://localhost:3000/api/weather/paris
curl http://localhost:3000/health
```

## Publier l'image sur Docker Hub

```bash
docker login
docker push sarcraft/weather-api:1.0.0
```

## Créer et publier le tag latest

```bash
docker tag sarcraft/weather-api:1.0.0 sarcraft/weather-api:latest
docker push sarcraft/weather-api:latest
```

## Vérifier les tags

```bash
docker images sarcraft/weather-api
```
