# Projet IPS des Lycées de la région Auverge-Rhône-Alpes

## Région choisie

Ce programme lit les fichiers CSV des Lycées de la France entière afin de récupérer leurs valeurs d'Indice de Position Sociale. Il calcule pour chaque niveau le nombre d'établissements ainsi que l'IPS moyen, minimum et maximum. 

Les résultats sont regroupés dans un tableau de synthèse puis enregistrés dans le fichier.

L'analyse est sur le périmètre de la région Auvergne-Rhône-Alpes. Afin de limiter les risques d'erreur de saisie dans les fichiers source, nous retiendrons le code région 84.

## La question



## Les données

les deux fichiers sont fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv et fr-en-ips-lycees-ap2023.csv, une ligne représente un établissement scolaire avec ses caractéristiques (commune, secteur, nom de l'établissement, IPS, etc.), la source (DEPP, data.education.gouv.fr), la licence (Licence Ouverte 2.0).

Avant d'exécuter le programme, copier les fichiers dans le dossier data/.

## L'installation

Les commandes d'installation depuis le dossier :

```
uv venv
uv pip install -r requirements.txt
```


## Lancer la commande

```
uv run python main.py
```

