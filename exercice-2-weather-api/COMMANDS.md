docker build -t cmoiwsh/weather-api:1.0.0 .
docker run -d -p 3000:3000 cmoiwsh/weather-api:1.0.0
curl http://localhost:3000/api/weather/paris
curl http://localhost:3000/health
docker login
docker push cmoiwsh/weather-api:1.0.0
docker tag cmoiwsh/weather-api:1.0.0 cmoiwsh/weather-api:latest
docker push cmoiwsh/weather-api:latest
docker images cmoiwsh/weather-api

Questions de reflexion : 
- On fait en premier pour utiliser le cache, en gros sa optimise 

- node:18-alpine est plus leger ducoup plus rapide

- En gros 'latest' c'est la version par default c'est a dire si quelq'un fait un docker pull sans precicer de tag, sa va prendre cette version 