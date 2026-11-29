
import pandas as pd

# Importer le dataset nettoyé
df = pd.read_csv("data/dataset_electricite.csv")

print("========== STRUCTURE DU DATASET ==========")

# Dimensions
print("Dimensions :", df.shape)

# Types des variables
print("\nTypes des variables :")
print(df.dtypes)

# Échantillon de 5 foyers
print("\nÉchantillon de 5 foyers :")
print(df.head())

# Statistiques descriptives
print("\nStatistiques des consommations :")
print(df[[
    "consommation_hiver_kwh",
    "consommation_ete_kwh"
]].describe())
