Construction de l'image: 

`docker build -t habyssal/weather-api:1.0.0 ./`


Check du contener présent:

`docker images`


Lancement du conteneur:

`docker run -d -p 3000:3000 habyssal/weather-api:1.0.0`


Faire le test local:

`curl http://localhost:3000/health curl http://localhost:3000/api/weather/paris`

Faire le publish:

`docker login`
`docker push habyssal/weather-api:1.0.0`

Faire le tag latest: 

`docker tag habyssal/weather-api:1.0.0 habyssal/weather-api:latest`
`docker push habyssal/weather-api:latest`

Verifier la double présence:

`docker images`