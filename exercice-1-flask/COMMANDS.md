# Commandes - Exercice 1

## Build de l'image

```bash
docker build -t hello-flask:1.0.0 .
```

## Lancer le conteneur

```bash
docker run -d -p 5000:5000 hello-flask:1.0.0
```

## Vérifier que l'application répond

```bash
curl http://localhost:5000
```

## Créer le tag latest

```bash
docker tag hello-flask:1.0.0 hello-flask:latest
```

## Vérifier la présence des deux tags

```bash
docker images hello-flask
```
