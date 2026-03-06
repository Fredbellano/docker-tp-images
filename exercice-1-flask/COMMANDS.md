Construction de l'image: 

`docker build -t hello-flask:1.0.0 ./`


Check du contener présent:

`docker images`


Lancement du conteneur:

`docker run -p 5000:5000 hello-flask:1.0.0`


Faire le tag latest: 

`docker tag hello-flask:1.0.0 hello-flask:latest`


Verifier la double présence:

`docker images`