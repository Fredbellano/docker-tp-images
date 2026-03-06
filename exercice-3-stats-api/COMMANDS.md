
docker build -t nasonny/stats-api:1.0.0 . 
docker run -d -p 8080:8080 --name stats-api nasonny/stats-api:1.0.0
docker push nasonny/stats-api:1.0.0      

docker build -t nasonny/stats-api:2.0.0 .   
docker run -d -p 8080:8080 --name stats-api nasonny/stats-api:2.0.0
docker push nasonny/stats-api:2.0.0

docker tag nasonny/stats-api:2.0.0 nasonny/stats-api:latest
docker push nasonny/stats-api:latest


## Questions de reflexion

- Quelle est la difference de taille entre `1.0.0` et `2.0.0` ?
  - Environ 8MB de différence entre la 2.0.0 et la 1.0.0 
- Pourquoi `pytest` ne doit pas rester dans l'image de production ?
  - Parceque c'est un truc pour effectuer des test en python
- Comment recuperer explicitement la version `1.0.0` depuis Docker Hub ?
  - docker pull nasonny/stats-api:1.0.0
