docker build -t raphaelbedleem/stats-api:1.0.0 .
docker push raphaelbedleem/stats-api:1.0.0
docker build -t raphaelbedleem/stats-api:2.0.0 .
docker push raphaelbedleem/stats-api:2.0.0
docker tag raphaelbedleem/stats-api:2.0.0 raphaelbedleem/stats-api:latest
docker push raphaelbedleem/stats-api:latest 

# Questions de reflexion
- Quelle est la difference de taille entre 1.0.0 et 2.0.0 ?
    - Il y a 8Mb de moins sur la 2.0.0
- Pourquoi pytest ne doit pas rester dans l'image de production ?
    - Pour réduire la taille de l'image 
- Comment recuperer explicitement la version 1.0.0 depuis Docker Hub ?
  - Il faut préciser explicitement le tag dans la commande "docker pull" 
    