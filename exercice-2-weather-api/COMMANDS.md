docker build -t nasonny/weather-api:1.0.0 . 

docker run -d -p 3000:3000 --name api nasonny/weather-api:1.0.0

docker login

docker push nasonny/weather-api:1.0.0 

docker tag nasonny/weather-api:1.0.0 nasonny/weather-api:latest

docker push nasonny/weather-api:latest

Question : 

- Pourquoi copier `package.json` avant le reste du code ?
  - Car c'est un fichier qui a peu de chance d'être modifier et donc sera plus rapide à copier 
- Quelle difference de taille entre `node:18` et `node:18-alpine` ?
  - La différence de taille est que la version alpine est plus petite que celle de base car elle contient que le minimum nécessaire
- A quoi sert le tag `latest` ?
  - Cela permet de si on fait juste un `docker pull node` on va récupérer la dernière version actuel de l'image