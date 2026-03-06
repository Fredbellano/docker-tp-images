# Partie 1

# DOCKERFILE -----------------
FROM python:3.12-slim
WORKDIR /app
COPY app.py requirements.txt ./
RUN pip install -r requirements.txt
EXPOSE 8080
CMD ["python", "app.py"]
# -----------------

# build la première app
docker build -t jarebyt/stats-api:1.0.0 .

# la lancer
docker run -d -p 8080:8080 --name stats-api jarebyt/stats-api:1.0.0

# Publier sur docker
docker push jarebyt/stats-api:1.0.0

# test
Pour tester l'api, il faut juste envoyer un tableau et ça nous retourne ce qu'il faut




# Partie 2

# build la deuxième app
docker build -t jarebyt/stats-api:2.0.0 .

# la lancer
docker run -d -p 8081:8081 --name stats-api-2 jarebyt/stats-api:2.0.0

# Publier sur docker
docker push jarebyt/stats-api:2.0.0

# tag latest + push
docker tag jarebyt/stats-api:2.0.0 jarebyt/stats-api:latest
docker push jarebyt/stats-api:latest



# Questions de réflexion

- La 1.0.0 fait 206MB (dans docker images) et la 2.0.0 fait 186MB. Cela nous fait 20MB d'économies pour + de contenu

- pytest ne doit pas rester dans l'image de production car le package ne sert qu'à exécuter des tests pendant le dev ou le build. Si la dépendance reste sur l'image de prod, cela alourdit sa taille inutilement.

- Il suffit de faire la commande "docker pull jarebyt/stats-api:1.0.0" pour récupérer explicitement la version 1.0.0 grâce au tag.