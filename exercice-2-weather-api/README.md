# Exercice 2 - API Node.js optimisee et publiee

Objectif: dockeriser une API Node.js, optimiser le build et publier l'image sur Docker Hub.

## Contexte

Tu disposes d'une API meteo Express qui expose:
- `GET /api/weather/:city`
- `GET /health`

## Fichiers du projet

- `index.js`
- `package.json`

## Travail a faire

1. Creer un `.dockerignore` pour exclure les fichiers inutiles du contexte de build. FAIT!

2. Creer un `Dockerfile` optimise qui:
- utilise `node:18-alpine` FAIT! 
- copie d'abord `package.json` FAIT!
- installe les dependances FAIT!
- copie ensuite le reste du code FAIT!
- expose le port `3000` FAIT!
- lance l'application FAIT!

3. Construire une image taggee avec ton username Docker Hub:
- `tonusername/weather-api:1.0.0` FAIT!

4. Tester l'application localement: FAIT!
- endpoint meteo sur `/api/weather/paris` FAIT!
- endpoint sante sur `/health` FAIT!

5. Publier l'image sur Docker Hub puis creer/publier le tag `latest`. FAIT!

6. Verifier que le repository Docker Hub est public et contient bien les deux tags. FAIT!

Les commandes doivent etre fournies dans un fichier separe `COMMANDS.md`. FAIT!

## Questions de reflexion

- Pourquoi copier `package.json` avant le reste du code ?
    Optimiser le cache !
- Quelle difference de taille entre `node:18` et `node:18-alpine` ?
    trop pour ne pas être pris en compte, il faut toujours prendre la taille pour nos besoins.
- A quoi sert le tag `latest` ?
    avoir un tag manuel pour avoir la version la plus recente plus facielement obtenable (latest au lieu d'une version precise.)

## Criteres de validation

- L'image finale fait moins de 150 MB FAIT!
- L'API repond correctement sur `/api/weather/paris` FAIT!
- L'image est visible sur Docker Hub: `tonusername/weather-api` FAIT!
- Les tags `1.0.0` et `latest` sont presents FAIT!
