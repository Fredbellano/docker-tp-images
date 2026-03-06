# Build de l'image
docker build -t hello-flask:1.0.0 .

# Vérification de l'images
docker images

# Lancement du conteneur
docker run -d --name hello-flask -p 5000:5000 hello-flask:1.0.0

# Vérification de l'application

# http://localhost:5000

curl http://localhost:5000

# Création du tag latest
docker tag hello-flask:1.0.0 hello-flask:latest

# Vérification des deux tags
docker images