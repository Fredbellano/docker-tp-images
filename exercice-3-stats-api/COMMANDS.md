# Commandes - Exercice 3

## Partie 1 - Version 1.0.0 (Dockerfile simple)

### Build

```bash
docker build -t sarcraft/stats-api:1.0.0 .
```

### Tester l'image 1.0.0

```bash
docker run -d -p 8080:8080 sarcraft/stats-api:1.0.0
curl -X POST http://localhost:8080/api/stats \
  -H "Content-Type: application/json" \
  -d '{"numbers": [1, 2, 3, 4, 5]}'
```

### Publier la version 1.0.0

```bash
docker login
docker push sarcraft/stats-api:1.0.0
```

---

## Partie 2 - Version 2.0.0 (multistage build)

### Build

```bash
docker build -t sarcraft/stats-api:2.0.0 .
```

### Tester l'image 2.0.0

```bash
docker run -d -p 8080:8080 sarcraft/stats-api:2.0.0
curl -X POST http://localhost:8080/api/stats \
  -H "Content-Type: application/json" \
  -d '{"numbers": [1, 2, 3, 4, 5]}'
curl -X POST http://localhost:8080/api/stats/median \
  -H "Content-Type: application/json" \
  -d '{"numbers": [1, 2, 3, 4, 5]}'
```

### Comparer les tailles

```bash
docker images sarcraft/stats-api
```

### Publier 2.0.0 et mettre latest sur 2.0.0

```bash
docker push sarcraft/stats-api:2.0.0
docker tag sarcraft/stats-api:2.0.0 sarcraft/stats-api:latest
docker push sarcraft/stats-api:latest
```

### Vérifier les tags

```bash
docker images sarcraft/stats-api
```
