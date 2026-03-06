Commandes suivantes :

Construire image avec tag
docker build -t hello-flask:1.0.0 . 

Lancer conteneur sur le port 5000
docker run -d -p 5000:5000 --name flask hello-flask:1.0.0

Construire image avec tag latest
docker tag hello-flask:1.0.0 hello-flask:latest

-> docker images
IMAGE                ID             DISK USAGE   CONTENT SIZE
hello-flask:1.0.0    b9484e405883     199MB           49MB    U   
hello-flask:latest   b9484e405883     199MB           49MB    U     