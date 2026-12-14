import matplotlib.pyplot as plt
import pandas as pd

# Région et années à étudier

code_region = 84
session = 2025
rentree = "2024-2025"


# Lire les deux fichiers ; uai doit rester du texte.
resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv",
    sep=";",
    dtype={"uai": str},
)
ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";", dtype={"uai": str})

# Garder la région et l'année demandées

mask_resultats = (resultats["code_region"] == code_region) & (
    resultats["annee"] == session
)
resultats = resultats[mask_resultats]

# print(resultats)

mask_ips = (ips["code_region_insee"] == code_region) & (
    ips["rentree_scolaire"] == rentree
)
ips = ips[mask_ips]

# print(ips)

# Garder uniquement les colonnes utiles

resultats = resultats[["uai", "secteur", "taux_men_total", "va_men_total"]].copy()

ips = ips[["uai", "ips_voie_gt"]].copy()

# Compter les valeurs manquantes de chaque colonne.
print("Valeurs manquantes dans le fichier des résultats : \n")
print(resultats.isna().sum())

print("\nValeurs manquantes dans le fichier IPS : \n")
print(ips.isna().sum())

# Joindre les deux fichiers sur UAI.

nombre_avant = len(resultats)

lycees = resultats.merge(ips[["uai", "ips_voie_gt"]], on="uai")

nombre_apres = len(lycees)

print(f"\nNombre de Lycées avant jointure : {nombre_avant}")
print(f"Nombre de Lycées après jointure : {nombre_apres}")

# Lycees absents
mask_absents = ~resultats["uai"].isin(ips["uai"])
# print("Lycée(s) absent(s) : ", resultats[mask_absents])

# Nbre de Lycées par secteur, taux de mentions moyen, IPS moyen, valeur ajoutée moyenne
stats = (
    lycees.groupby("secteur")
    .agg(
        nb_lycees=("uai", "count"),
        taux_mentions_moyen=("taux_men_total", "mean"),
        ips_moyen=("ips_voie_gt", "mean"),
        va_moyenne=("va_men_total", "mean"),
    )
    .round(1)
    .reset_index()
)
print("\nRésultats par secteur\n")
print(stats.to_markdown(index=False))


# Calcul de la corrélation entre l'IPS et le taux de mentions
correlation = lycees["ips_voie_gt"].corr(lycees["taux_men_total"])

print(f"\nCorrélation IPS / taux de mentions : {correlation:.2f}\n")

# Une couleur par secteur, la même dans les deux graphes
couleurs = {"public": "tab:blue", "privé sous contrat": "tab:orange"}

# 1. Nuage de points : une couleur par secteur
for secteur in ["public", "privé sous contrat"]:
    groupe = lycees[lycees["secteur"] == secteur]
    plt.scatter(
        groupe["ips_voie_gt"],
        groupe["taux_men_total"],
        label=secteur,
        color=couleurs[secteur],
    )

plt.xlabel("IPS de la voie générale et technologique")
plt.ylabel("Taux de mentions, en %")
plt.title("IPS et taux de mentions des lycées")
plt.legend()
plt.figtext(0.01, 0.01, "Source : DEPP, bac 2025 et IPS 2024-2025", fontsize=8)
plt.savefig("figures/nuage-ips-mentions.png")
plt.show()


# 2. Taux de mentions moyen par tranche d'IPS et par secteur
bornes = [0, 110, 125, 140, 200]
noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]
lycees["tranche"] = pd.cut(lycees["ips_voie_gt"], bins=bornes, labels=noms)


moyennes = lycees.groupby(["tranche", "secteur"], observed=False)[
    "taux_men_total"
].mean()
tableau = moyennes.unstack()
print("\nTaux de mentions moyen par tranche d'IPS et par secteur\n")
print(tableau.round(1).fillna("Néant").to_markdown())
print("\nEffectifs par tranche d'IPS et par secteur\n")
print(
    lycees.groupby(["tranche", "secteur"], observed=False)
    .size()
    .unstack()
    .fillna("Néant")
    .to_markdown(),
)

tableau.plot(kind="bar", color=[couleurs[s] for s in tableau.columns])

############################################################
# Ajouter les effectifs dans le graphique (public)
############################################################

FONTSIZE_EFFECTIFS = 8
ECART_RECTANGLE_EFFECTIF = 2
COLOR_EFFECTIFS = "black"
DECALAGE_EFFECTIFS_PRIVES = 0.25


ips_moyens_publics = tableau["public"].tolist()
effectifs_public = (
    lycees.groupby(["tranche", "secteur"], observed=False)
    .size()
    .unstack()["public"]
    .tolist()
)

compteur = 0
for ips_moyen, effectif in zip(ips_moyens_publics, effectifs_public):
    plt.annotate(
        f"n={effectif}",
        (compteur, ips_moyen + ECART_RECTANGLE_EFFECTIF),
        fontsize=FONTSIZE_EFFECTIFS,
        color=COLOR_EFFECTIFS,
    )
    compteur += 1

############################################################
# Ajouter les effectifs dans le graphique (prive)
############################################################
ips_moyens_prives = tableau["privé sous contrat"].tolist()
effectifs_prives = (
    lycees.groupby(["tranche", "secteur"], observed=False)
    .size()
    .unstack()["privé sous contrat"]
    .tolist()
)

compteur = 0
for ips_moyen, effectif in zip(ips_moyens_prives, effectifs_prives):
    plt.annotate(
        f"n={effectif}",
        (compteur - DECALAGE_EFFECTIFS_PRIVES, ips_moyen + ECART_RECTANGLE_EFFECTIF),
        fontsize=FONTSIZE_EFFECTIFS,
        color=COLOR_EFFECTIFS,
    )
    compteur += 1


plt.xlabel("Tranche d'IPS")
plt.ylabel("Taux de mentions moyen, en %")
plt.title("Taux de mentions moyen par tranche d'IPS")
plt.xticks(rotation=0)
plt.figtext(0.01, 0.01, "Source : DEPP, bac 2025 et IPS 2024-2025", fontsize=8)
plt.savefig("figures/tranches-ips.png")
plt.show()
