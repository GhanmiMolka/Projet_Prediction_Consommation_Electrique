
import pandas as pd
import os

# 1. Définir les chemins des fichiers
fichier_excel = "data/reponses_enquete.xlsx"
fichier_csv = "data/dataset_electricite.csv"

# 2. Importer les données Excel
df = pd.read_excel(fichier_excel)

print("========== DATASET ORIGINAL ==========")
print("Nombre de lignes :", df.shape[0])
print("Nombre de colonnes :", df.shape[1])

# 3. Supprimer les colonnes entièrement vides
df = df.dropna(axis=1, how="all")

# 4. Supprimer les éventuelles lignes entièrement vides
df = df.dropna(axis=0, how="all")

# 5. Supprimer les doublons exacts
df = df.drop_duplicates()

# 6. Convertir la colonne de date
df["Horodateur"] = pd.to_datetime(df["Horodateur"])

# 7. Vérifier les données
print("\n========== DATASET NETTOYE ==========")
print("Nombre de lignes :", df.shape[0])
print("Nombre de colonnes :", df.shape[1])

print("\n========== VALEURS MANQUANTES ==========")
print(df.isnull().sum())

# 8. Afficher les premières réponses
print("\n========== PREMIER ECHANTILLON ==========")
print(df.head())

# 8.1 Renommer les colonnes pour faciliter l'analyse

nouveaux_noms = {
    "Horodateur": "date_reponse",
    "Dans quelle région de Tunisie habitez-vous ?": "region",
    "Quel est votre type de logement ?": "type_logement",
    "Quelle est la superficie approximative de votre logement en m² ?": "superficie",
    "Combien de personnes vivent habituellement dans votre foyer ?": "nombre_personnes",
    "Quel est le type de votre compteur ?": "type_compteur",
    "Le logement est-il équipé d'un chauffage électrique ?": "chauffage_electrique",
    "Le logement est-il équipé d'un climatiseur ?": "climatiseur",
    "Le logement est-il équipé d'un chauffe-eau électrique ?": "chauffe_eau",
    "Le logement est-il équipé d'une machine à laver  ?": "machine_laver",
    "Avez-vous un lave-vaisselle ?": "lave_vaisselle",
    "Avez-vous un four électrique ?": "four_electrique",
    "À quelle fréquence utilisez-vous le climatiseur en été ?": "frequence_climatiseur",
    "Combien de fois utilisez-vous la machine à laver par semaine ?": "frequence_machine_laver",
    "Combien d'heures par jour utilisez-vous généralement le chauffage électrique en hiver ?": "heures_chauffage_hiver",
    "Comment décririez-vous vos habitudes d’économie d’électricité ?": "habitudes_economie",
    "Quel est le montant habituel de votre facture d’électricité pour la période hivernale, en dinars tunisiens (TND) ?": "facture_hiver",
    "Quel est le montant habituel de votre facture d’électricité pour la période estivale, en dinars tunisiens (TND) ?": "facture_ete",
    "Les montants indiqués correspondent-ils à vos factures habituelles, sans anciens impayés ni frais exceptionnels ?": "factures_habituelles",
    "Quel est votre niveau de confiance dans vos reponses ?": "niveau_confiance",
    "Puissance du compteur": "puissance_compteur",
    "Consommation moyenne en hiver": "consommation_hiver_kwh",
    "Consommation moyenne en ete": "consommation_ete_kwh"
}

df = df.rename(columns=nouveaux_noms)

print("\n========== NOUVELLE STRUCTURE ==========")
print(df.columns.tolist())


# 9. Enregistrer le dataset propre
df.to_csv(fichier_csv, index=False, encoding="utf-8-sig")

print("\nDataset enregistré avec succès !")
print("Fichier :", fichier_csv)
