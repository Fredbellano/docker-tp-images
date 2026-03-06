# Build de l'image
docker build -t ralleman974/weather-api:1.0.0 .

# Vérification de l'images
docker images

# Lancement du conteneur
docker run -d --name weather-api -p 3000:3000 ralleman974/weather-api:1.0.0

# Vérification 
curl http://localhost:3000/health
curl http://localhost:3000/api/weather/paris

# Création du tag latest
docker tag ralleman974/weather-api:1.0.0 ralleman974/weather-api:latest

# Vérification 
docker images ralleman974/weather-api

# Se connecter à Docker Hub
docker login

# Push de l'image
docker push ralleman974/weather-api:1.0.0
docker push ralleman974/weather-api:latest



- Pourquoi copier `package.json` avant le reste du code ?

Parce que Docker met en cache les couches.
Si seul le code change mais pas package.json, Docker réutilise la couche où les dépendances ont déjà été installées, donc le build est plus rapide.

- Quelle difference de taille entre `node:18` et `node:18-alpine` ?

node:18-alpine est beaucoup plus légère que node:18 

- A quoi sert le tag `latest` ?

Il sert a préciser la version la plus récente, latest peut changer a tous moment.
De plus de base si aucun tag n'est présent docker utilise de base latest.