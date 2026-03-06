# Build de l'image 
docker build -t hello-flask:1.0.0 .

# Lancer le container
docker run -d -p 5000:5000 --name hello-flask hello-flask:1.0.0

# Tag latest
docker tag hello-flask:1.0.0 hello-flask:latest

# Vérifier les deux tags
docker images 

PS C:\Bureau\ESGI\docker-tp-images\exercice-1-flask> docker images
REPOSITORY                     TAG       IMAGE ID       CREATED          SIZE
hello-flask                    1.0.0     322c5733db3e   46 seconds ago   199MB
hello-flask                    latest    322c5733db3e   46 seconds ago   199MB