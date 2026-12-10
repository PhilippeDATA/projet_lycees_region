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
print("Valeurs manquantes dans le fichier des résultats :")
print(resultats.isna().sum())

print("\nValeurs manquantes dans le fichier IPS :")
print(ips.isna().sum())

# Joindre les deux fichiers sur UAI.

nombre_avant = len(resultats)
lycees = resultats.merge(ips, on="uai")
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
print("\n", stats.to_string(index=False))


# Calcul de la corrélation entre l'IPS et le taux de mentions

correlation = lycees["ips_voie_gt"].corr(lycees["taux_men_total"])

print(f"\nCorrélation IPS / taux de mentions : {correlation:.2f}")

# Nuage de points

# lycees.plot.scatter(x="ips_voie_gt", y="taux_men_total")

public = lycees[lycees["secteur"] == "public"]
prive = lycees[lycees["secteur"] == "privé sous contrat"]

plt.figure(figsize=(8, 6))

plt.scatter(
    prive["ips_voie_gt"],
    prive["taux_men_total"],
    color="blue",
    label="privé sous contrat",
)

plt.scatter(
    public["ips_voie_gt"], public["taux_men_total"], color="red", label="public"
)

plt.xlabel("IPS")
plt.ylabel("Taux de mentions (%)")
plt.title("IPS et taux de mentions")
plt.legend()

plt.savefig("figures/ips_mentions.png", bbox_inches="tight")

plt.show()


# Graphique en barre
# Création des tranches d'IPS
bornes = [0, 110, 125, 140, float("inf")]
etiquettes = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]

lycees["tranche_ips"] = pd.cut(
    lycees["ips_voie_gt"], bins=bornes, labels=etiquettes, right=False
)

# Taux de mentions moyen

moyennes = (
    lycees.groupby(["tranche_ips", "secteur"], observed=True)["taux_men_total"]
    .mean()
    .unstack()
)

# Effectifs
effectifs = (
    lycees.groupby(["tranche_ips", "secteur"], observed=True)["taux_men_total"]
    .size()
    .unstack(fill_value=0)
)

# Graphique
ax = moyennes.plot(kind="bar", figsize=(10, 6), width=0.8)

# Ajout des valeurs et des effectifs
for i, secteur in enumerate(moyennes.columns):
    for j, tranche in enumerate(moyennes.index):
        valeur = moyennes.loc[tranche, secteur]

        if pd.notna(valeur):
            n = effectifs.loc[tranche, secteur]

            ax.text(
                j + (i - 0.5) * 0.35,
                valeur + 1,
                f"{valeur:.1f}\nn={n}",
                ha="center",
                fontsize=8,
            )

plt.title("Taux de mentions par tranche d'IPS")
plt.xlabel("IPS de la voie générale et technologique")
plt.ylabel("Taux de mentions moyen (%)")
plt.legend(title="")
plt.tight_layout()

plt.xticks(rotation=0)
plt.savefig("figures/mentions_par_tranche_ips.png", bbox_inches="tight")

plt.show()
