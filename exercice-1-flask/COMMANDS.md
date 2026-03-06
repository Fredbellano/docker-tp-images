
# Construire l'image avec le tag `hello-flask:1.0.0`

```bash
docker build -t hello-flask:1.0.0 .
```

# Lancer le conteneur et verifier que l'application repond sur `http://localhost:5000`.

```bash
docker run --name hello-flask-conteneur -p 5000:5000 -d hello-flask:1.0.0
```

```bash
curl http://localhost:5000
```

# Creer le tag `hello-flask:latest` et vérifier leur présence 

```bash
docker tag hello-flask:1.0.0 hello-flask:latest
```

```bash
docker images hello-flask
```
