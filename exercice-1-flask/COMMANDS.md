# Build image :
docker build -t hello-flask:1.0.0 .

# Lancer le container :
docker run -d -p 5000:5000 --name container-ex1 hello-flask:1.0.0

# Vérification de la réponse http de l'application :
curl http://localhost:5000

# Création tag avec l'alias latest :
docker tag hello-flask:1.0.0 hello-flask:latest

# Vérification du tag :
docker images hello-flask