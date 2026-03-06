docker build -t tonusername/weather-api:1.0.0 .

docker run --name weather-api -p 3000:3000 tonusername/weather-api:1.0.0

# verifier si ca fonctionne
curl http://localhost:3000/health
curl http://localhost:3000/api/weather/paris

# ou directement sur votre navigateur
http://localhost:3000/health
http://localhost:3000/api/weather/paris

docker tag tonusername/weather-api:1.0.0 tonusername/weather-api:latest

docker login

docker push tonusername/weather-api:1.0.0
docker push tonusername/weather-api:latest

docker images | findstr weather-api


# QUESTION REFLEXION

1. Si le package ne change pas, la partie npm install est réutilisé, les prochains builds sont plus rapide meme si index change
2. apline est une version minimal de node:18 et ne possède pas toute les commandes de bases que l'ont peut retrouver sur la version node:18, ce qui la rends plus légère
3. Tag par défaut par docker quand il n'y en a pas