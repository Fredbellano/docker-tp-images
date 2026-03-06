cd d:\DOcker\KabilMarwane-docker-tp-images\exercice-3-stats-api

# 2) Construire et tester la version 2.0.0
docker build -t cmoiwsh/stats-api:2.0.0 .
docker run -d --name stats-api-v2 -p 8080:8080 cmoiwsh/stats-api:2.0.0
curl.exe -X POST "http://localhost:8080/api/stats" -H "Content-Type: application/json" -d "{\"numbers\":[1,2,3,4,5]}"
curl.exe -X POST "http://localhost:8080/api/stats/median" -H "Content-Type: application/json" -d "{\"numbers\":[1,2,3,4,5]}"

# 3) Comparer la taille des images 1.0.0 et 2.0.0
docker images cmoiwsh/stats-api

# 4) Publier 1.0.0 et 2.0.0, puis mettre latest sur 2.0.0
docker login
docker push cmoiwsh/stats-api:1.0.0
docker push cmoiwsh/stats-api:2.0.0
docker tag cmoiwsh/stats-api:2.0.0 cmoiwsh/stats-api:latest
docker push cmoiwsh/stats-api:latest
