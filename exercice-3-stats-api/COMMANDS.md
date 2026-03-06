Construction de l'image: 

`docker build -t habyssal/stats-api:1.0.0 ./`


Check du contener présent:

`docker images`


Lancement du conteneur:

`docker run -d -p 8080:8080 habyssal/stats-api:1.0.0`

Faire le publish:

`docker login`
`docker push habyssal/weather-api:1.0.0`




Construction de l'image: 

`docker build -t habyssal/stats-api:2.0.0 .`


Comparer les tailles:

`docker images habyssal/stats-api`


Lanceement du conteneur:

`docker run -d -p 8080:8080 habyssal/stats-api:2.0.0`


Les publishs a la fin:

`docker push habyssal/stats-api:2.0.0`
`docker tag habyssal/stats-api:2.0.0 habyssal/stats-api:latest`
`docker push habyssal/stats-api:latest`
`docker images habyssal/stats-api`