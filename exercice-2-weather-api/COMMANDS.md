- docker build -t raphaelbedleem/weather-api:1.0.0 .
- docker login
- docker push raphaelbedleem/weather-api:1.0.0
- docker tag raphaelbedleem/weather-api:1.0.0 raphaelbedleem/weather-api:latest
- docker push raphaelbedleem/weather-api:latest 


- Pourquoi copier `package.json` avant le reste du code ?
  - optimisation du cache — évite de
    réinstaller si inchangé 
- Quelle difference de taille entre `node:18` et `node:18-alpine` ?
    - node:18-alpine est environ 5 à 6 fois plus petite que node:18.
- A quoi sert le tag `latest` ?
    - A installer directement cette version si on ne précise pas le tag