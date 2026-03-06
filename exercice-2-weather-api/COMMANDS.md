# Build de l'image 
docker build -t jarebyt/weather-api:1.0.0 .

# Lancer le container
docker run -d -p 3000:3000 --name weather-api jarebyt/weather-api:1.0.0

# Publier sur docker
docker push jarebyt/weather-api:1.0.0

# Creer puis publier latest
docker tag jarebyt/weather-api:1.0.0 jarebyt/weather-api:latest
docker push jarebyt/weather-api:latest

# Docker Hub
Mon docker hub est bien public



# Questions de reflexion

- On copie package.json avant le reste du code afin d'optimiser le cache. Cela permet d'installer toutes les dépendances en premier.

- Node:18 est l'image complète comprenant plein d'outils installés par défaut qui ne sont pas forcément toujours utile pour nos usages. La version alpine ne contient que le stricte minimum pour faire fonctionner le conteneur.

- Le tag latest permet d'indiquer aux autres utilisateurs qui souhaitent utiliser notre image qu'il s'agit de la dernière version à jour de celle-ci. Il s'agit également souvent de la plus "stable", version de production.
