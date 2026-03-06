docker build -t hello-flask:1.0.0 .

docker run --name hello-flask-container -p 5000:5000 hello-flask:1.0.0

http://localhost:5000

docker tag hello-flask:1.0.0 hello-flask:latest

docker images hello-flask