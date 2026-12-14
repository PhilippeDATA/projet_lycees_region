# Projet d'analyse de la corrélation entre l'IPS et le taux de mentions au baccalauréat des lycées de la région Auvergne-Rhône-Alpes

## Région choisie

Ce programme lit les fichiers CSV des Lycées de la France afin de récupérer leurs valeurs d'Indice de Position Sociale. Il calcule pour chaque niveau le nombre d'établissements ainsi que l'IPS moyen, minimum et maximum. 

Les résultats sont regroupés dans des tableaux de synthèse puis utilisés pour produire les graphiques d'analyse.

L'analyse porte sur le périmètre de la région Auvergne-Rhône-Alpes. Afin de limiter les risques d'erreur de saisie dans les fichiers source, nous retiendrons le code région 84.

## La question d'analyse

L'objectif de ce projet est d'étudier le lien entre l'Indice de Position Sociale (IPS) des lycées et leur taux de mentions au baccalauréat.

L'étude vise également à comparer les résultats des lycées publics et privés sous contrat en tenant compte du niveau d'IPS des établissements.


## Région étudiée et données utilisées

Région étudiée : Auvergne-Rhône-Alpes
- Session du baccalauréat : 2025
- Rentrée scolaire : 2024-2025

Les deux fichiers utilisés sont :

- `fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv`
- `fr-en-ips-lycees-ap2023.csv`

Une ligne représente un établissement scolaire avec ses caractéristiques (commune, secteur, nom de l'établissement, IPS, etc.).

### Indicateurs de résultats des lycées

- La source : la Direction de l'Évaluation, de la Prospective et de la Performance du Ministère de l'Éducation Nationale
- Données utilisées :
    - UAI
    - Secteur
    - Taux de mentions
    - Valeur ajoutée des mentions

Lien : https://data.education.gouv.fr

Licence : Licence Ouverte 2.0

### IPS des lycées

- La source : la Direction de l'Évaluation, de la Prospective et de la Performance du Ministère de l'Éducation Nationale
- Données utilisées :
    - UAI
    - IPS voie générale et technologique

Lien : https://data.education.gouv.fr

Licence : Licence Ouverte 2.0

IMPORTANT : Avant d'exécuter le programme, copier les fichiers dans le dossier `data/`.

## Préparation des données

1. Lecture des deux fichiers CSV avec pandas
2. Conservation du code région 84 (Auvergne-Rhône-Alpes)
3. Sélection de la session 2025
4. Sélection de la rentrée scolaire 2024-2025
5. Conservation des valeurs utiles
6. Contrôle des valeurs manquantes
7. Jointure des deux fichiers à l'aide du code UAI
8. Calcul d'indicateurs statistiques par secteur

## Installation

Les commandes d'installation à exécuter depuis le dossier du projet :

```bash
uv venv
uv pip install -r requirements.txt
```


### Lancement

Depuis le répertoire du projet :

```bash
uv run python main.py
```

Les graphiques sont enregistrés dans le dossier `figures/`.


## Résultats par secteur

Les statistiques calculées pour chaque secteur sont :

- nombre de lycées
- taux de mentions moyen
- IPS moyen
- valeur ajoutée moyenne


### Effectifs par tranche d'IPS et par secteur
| tranche      |   privé sous contrat |   public |
|:-------------|---------------------:|---------:|
| moins de 110 |                    5 |       58 |
| 110 à 125    |                   36 |       88 |
| 125 à 140    |                   43 |       27 |
| plus de 140  |                   18 |        2 |

### Taux de mentions moyen par tranche d'IPS et par secteur

| tranche      |   privé sous contrat |   public |
|:-------------|---------------------:|---------:|
| moins de 110 |                 57   |     48.6 |
| 110 à 125    |                 64.2 |     63.6 |
| 125 à 140    |                 75.1 |     75   |
| plus de 140  |                 83.3 |     80.5 |

### Taux de mentions moyen, IPS moyen et Valeur ajoutée moyenne par secteur

| secteur            |   nb_lycees |   taux_mentions_moyen |   ips_moyen |   va_moyenne |
|:-------------------|------------:|----------------------:|------------:|-------------:|
| privé sous contrat |         102 |                  71.8 |       128.7 |         -1.4 |
| public             |         175 |                  60.6 |       114.1 |         -2.2 |


Le secteur privé sous contrat présente un IPS moyen plus élevé que le secteur public et obtient également un taux de mentions moyen supérieur.

La valeur ajoutée moyenne est négative dans les deux secteurs (-1.4 et -2.2 points)

## Figure 1 : Corrélation entre IPS et taux de mentions

![Nuage de points](figures/nuage-ips-mentions.png)

### Analyse

On observe une corrélation positive nette entre l'IPS et le taux de mentions.

Les établissements ayant un IPS élevé obtiennent généralement davantage de mentions.

Les lycées privés sous contrat sont davantage concentrés dans les valeurs élevées d'IPS, ce qui peut contribuer à expliquer une partie de leurs meilleurs résultats moyens.

## Figure 2 : Taux de mentions moyen par tranche d'IPS

![Tranches IPS](figures/tranches-ips.png)


### Analyse

Le taux de mentions augmente fortement avec l'IPS :

| Tranche d'IPS | Taux de mentions moyen |
|---------------|-----------------------|
| moins de 110 | environ 50 à 60 % |
| 110 à 125 | environ 64 % |
| 125 à 140 | environ 75 % |
| plus de 140 | plus de 80 % |

À IPS comparable, les écarts entre public et privé restent relativement limités.

En revanche, lorsque l'on compare l'ensemble des établissements sans tenir compte de l'IPS, le privé sous contrat obtient de meilleurs résultats moyens, notamment parce qu'il est davantage représenté dans les tranches d'IPS les plus élevées.

# Conclusion

Cette étude met en évidence une corrélation marquée (coefficient de corrélation : 0,77) entre l'Indice de Position Sociale (IPS) et le taux de mentions au baccalauréat.

En Auvergne-Rhône-Alpes, les lycées présentant un IPS élevé obtiennent en moyenne davantage de mentions. Le secteur privé sous contrat affiche globalement de meilleurs résultats, mais l'analyse montre qu'une part importante de cet écart s'explique par des différences d'IPS entre établissements.

L'IPS apparaît ainsi comme un facteur fortement associé à la réussite au baccalauréat avec une mention, même s'il ne permet pas à lui seul d'expliquer l'ensemble des résultats observés.
