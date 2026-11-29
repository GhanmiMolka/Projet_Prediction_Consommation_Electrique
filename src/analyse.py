
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Configuration des graphiques
sns.set_theme(style="whitegrid")

# Créer un dossier pour les graphiques
os.makedirs("resultats", exist_ok=True)

# 1. Charger le dataset
df = pd.read_csv(
    "data/dataset_electricite.csv",
    parse_dates=["date_reponse"]
)

# Corriger le nom de la dernière variable
ancien_nom = "Combien d'heures par jour utilisez-vous généralement le chauffage électrique en hiver ?"

df = df.rename(columns={
    ancien_nom: "heures_chauffage_hiver"
})

print("========== INFORMATIONS GENERALES ==========")
print("Nombre de foyers :", len(df))
print("Nombre de variables :", len(df.columns))

# 2. Statistiques descriptives
print("\n========== STATISTIQUES DES CONSOMMATIONS ==========")

colonnes_consommation = [
    "consommation_hiver_kwh",
    "consommation_ete_kwh"
]

print(df[colonnes_consommation].describe().round(2))

# 3. Comparaison des consommations par saison
moyennes = df[colonnes_consommation].mean()

print("\n========== CONSOMMATION MOYENNE ==========")
print("Hiver :", round(moyennes["consommation_hiver_kwh"], 2), "kWh")
print("Été :", round(moyennes["consommation_ete_kwh"], 2), "kWh")

# 4. Consommation moyenne selon la région
print("\n========== CONSOMMATION PAR REGION ==========")

print(
    df.groupby("region")[
        colonnes_consommation
    ].mean().round(2)
)

# 5. Consommation selon le type de logement
print("\n========== CONSOMMATION PAR TYPE DE LOGEMENT ==========")

print(
    df.groupby("type_logement")[
        colonnes_consommation
    ].mean().round(2)
)

# 6. Consommation selon le nombre de personnes
print("\n========== CONSOMMATION SELON LE NOMBRE DE PERSONNES ==========")

print(
    df.groupby("nombre_personnes")[
        colonnes_consommation
    ].mean().round(2)
)

# 7. Graphique : comparaison hiver / été

plt.figure(figsize=(8, 5))

moyennes.plot(
    kind="bar",
    color=["steelblue", "orange"]
)

plt.title("Consommation électrique moyenne : hiver vs été")
plt.xlabel("Saison")
plt.ylabel("Consommation (kWh)")
plt.xticks(
    [0, 1],
    ["Hiver", "Été"],
    rotation=0
)

plt.tight_layout()
plt.savefig("resultats/consommation_saisons.png")
plt.show()


# 8. Graphique : consommation selon la région

plt.figure(figsize=(10, 6))

sns.barplot(
    data=df,
    x="region",
    y="consommation_ete_kwh",
    errorbar=None
)

plt.title("Consommation électrique estivale par région")
plt.xlabel("Région")
plt.ylabel("Consommation moyenne (kWh)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("resultats/consommation_regions.png")
plt.show()


# 9. Graphique : consommation selon le climatiseur

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="climatiseur",
    y="consommation_ete_kwh"
)

plt.title("Consommation estivale selon la présence d'un climatiseur")
plt.xlabel("Présence d'un climatiseur")
plt.ylabel("Consommation (kWh)")

plt.tight_layout()
plt.savefig("resultats/consommation_climatiseur.png")
plt.show()


# 10. Distribution des consommations

plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="consommation_ete_kwh",
    bins=20,
    kde=True
)

plt.title("Distribution de la consommation électrique estivale")
plt.xlabel("Consommation (kWh)")
plt.ylabel("Nombre de foyers")

plt.tight_layout()
plt.savefig("resultats/distribution_ete.png")
plt.show()

print("\nTous les graphiques ont été enregistrés dans le dossier resultats.")


# 11. Matrice de corrélation

variables_numeriques = [
    "superficie",
    "nombre_personnes",
    "puissance_compteur",
    "facture_hiver",
    "facture_ete",
    "consommation_hiver_kwh",
    "consommation_ete_kwh"
]

correlation = df[variables_numeriques].corr()

print("\n========== MATRICE DE CORRELATION ==========")
print(correlation.round(2))

plt.figure(figsize=(11, 8))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Matrice de corrélation des variables numériques")
plt.tight_layout()

plt.savefig("resultats/matrice_correlation.png")
plt.show()


# 12. Consommation selon les équipements

equipements = [
    "climatiseur",
    "chauffage_electrique",
    "chauffe_eau",
    "machine_laver",
    "lave_vaisselle",
    "four_electrique"
]

for equipement in equipements:

    print(f"\nConsommation selon : {equipement}")

    resultat = df.groupby(equipement)[
        ["consommation_hiver_kwh", "consommation_ete_kwh"]
    ].mean().round(2)

    print(resultat)

# 13. Détection des consommations inhabituelles avec IQR

for colonne in [
    "consommation_hiver_kwh",
    "consommation_ete_kwh"
]:

    Q1 = df[colonne].quantile(0.25)
    Q3 = df[colonne].quantile(0.75)

    IQR = Q3 - Q1

    limite_inf = Q1 - 1.5 * IQR
    limite_sup = Q3 + 1.5 * IQR

    valeurs_anormales = df[
        (df[colonne] < limite_inf) |
        (df[colonne] > limite_sup)
    ]

    print(f"\nConsommations inhabituelles : {colonne}")
    print("Limite inférieure :", round(limite_inf, 2))
    print("Limite supérieure :", round(limite_sup, 2))
    print("Nombre de foyers concernés :", len(valeurs_anormales))

    print(
        valeurs_anormales[
            ["region", "nombre_personnes", colonne]
        ]
    )

