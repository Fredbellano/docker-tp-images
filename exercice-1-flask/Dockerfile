# Image de base
FROM python:3.12-slim

# Dossier de travail dans le conteneur
WORKDIR /app

# Copier les fichiers du projet
COPY . /app

# Installer les dépendances si requirements.txt existe
RUN pip install --no-cache-dir -r requirements.txt

# Commande pour lancer le programme
CMD ["python", "app.py"]