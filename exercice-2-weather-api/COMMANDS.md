# Build
docker build -t lxquaver/weather-api:1.0.0 .

# Run le container
docker run -d -p 3000:3000 --name weather-app lxquaver/weather-api:1.0.0

# Test météo Paris
curl http://localhost:3000/api/weather/paris

# Test health check
curl http://localhost:3000/health

# Connexion docker
docker login

# Envoi du tag 1.0.0
docker push lxquaver/weather-api:1.0.0 

# Création et envoi du tag latest
docker tag lxquaver/weather-api:1.0.0 lxquaver/weather-api:latest
docker push lxquaver/weather-api:latest


# Questions de reflexion
- Pourquoi copier `package.json` avant le reste du code ?
On copie package.json avant le code pour optimiser le cache des couches. Ainsi, docker ne réexecute npm install que si le fichier package.json est modifié.

- Quelle difference de taille entre `node:18` et `node:18-alpine` ?
node:18 fait environ 900 Mo - 1 Go tandis que node:18-alpine pèse environ 160 Mo
- A quoi sert le tag `latest` ?
Ce tag sert d'étiquette pour indiquer que la version nommée ainsi est la version stable la plus récente de l'image