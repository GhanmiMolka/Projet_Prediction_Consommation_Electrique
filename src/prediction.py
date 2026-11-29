import pandas as pd
import numpy as np
import os
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split, KFold, cross_val_score
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. CHARGEMENT ET NETTOYAGE DES DONNÉES
 
print("========== CHARGEMENT DES DONNÉES ==========")
df = pd.read_csv("data/dataset_electricite.csv")
df.columns = df.columns.str.strip()

# On s'assure que les colonnes sont bien nommées
if "Combien d'heures par jour utilisez-vous généralement le chauffage électrique en hiver ?" in df.columns:
    df = df.rename(columns={
        "Combien d'heures par jour utilisez-vous généralement le chauffage électrique en hiver ?": "heures_chauffage_hiver"
    })

# Filtrage des valeurs aberrantes (sécurité supplémentaire)
df = df[
    (df["consommation_hiver_kwh"] > 10) & (df["consommation_hiver_kwh"] < 800) &
    (df["consommation_ete_kwh"] > 10) & (df["consommation_ete_kwh"] < 800)
]

print(f"Nombre de foyers pour l'entraînement : {len(df)}")

# 2. VARIABLES
variables_X = [
    "type_logement", "superficie", "nombre_personnes", "type_compteur",
    "chauffage_electrique", "climatiseur", "chauffe_eau", "machine_laver",
    "lave_vaisselle", "four_electrique", "frequence_climatiseur",
    "frequence_machine_laver", "heures_chauffage_hiver", "habitudes_economie"
]

cible_hiver = "consommation_hiver_kwh"
cible_ete = "consommation_ete_kwh"

X = df[variables_X].copy()
y_hiver = np.log1p(df[cible_hiver]) # Transformation Log pour stabiliser
y_ete = np.log1p(df[cible_ete])

# 3. PREPROCESSING
variables_numeriques = X.select_dtypes(include=["number"]).columns.tolist()
variables_categorielles = X.select_dtypes(include=["object", "category"]).columns.tolist()

preprocesseur = ColumnTransformer(
    transformers=[
        ("num", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ]), variables_numeriques),
        ("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ]), variables_categorielles)
    ]
)

# 4. COMPARAISON DES MODÈLES
X_train, X_test, y_train_h, y_test_h = train_test_split(X, y_hiver, test_size=0.2, random_state=42)
_, _, y_train_e, y_test_e = train_test_split(X, y_ete, test_size=0.2, random_state=42)

modeles_a_tester = {
    "LinearRegression": LinearRegression(),
    "Ridge": Ridge(alpha=1.0),
    "RandomForest": RandomForestRegressor(n_estimators=200, max_depth=8, random_state=42),
    "GradientBoosting": GradientBoostingRegressor(n_estimators=200, max_depth=4, random_state=42)
}

resultats = {"Hiver": {}, "Ete": {}}

print("\n========== ÉVALUATION DES MODÈLES ==========")

for nom, modele in modeles_a_tester.items():
    # Test HIVER
    pipeline_h = Pipeline([("prep", preprocesseur), ("mod", modele)])
    pipeline_h.fit(X_train, y_train_h)
    preds_h = np.expm1(pipeline_h.predict(X_test))
    mae_h = mean_absolute_error(np.expm1(y_test_h), preds_h)
    resultats["Hiver"][nom] = {"MAE": mae_h, "pipeline": pipeline_h}
    
    # Test ETE
    pipeline_e = Pipeline([("prep", preprocesseur), ("mod", modele)])
    pipeline_e.fit(X_train, y_train_e)
    preds_e = np.expm1(pipeline_e.predict(X_test))
    mae_e = mean_absolute_error(np.expm1(y_test_e), preds_e)
    resultats["Ete"][nom] = {"MAE": mae_e, "pipeline": pipeline_e}
    
    print(f"{nom:20} -> MAE Hiver: {mae_h:6.2f} kWh | MAE Été: {mae_e:6.2f} kWh")

# 5. SÉLECTION DU MEILLEUR MODÈLE
meilleur_hiver = min(resultats["Hiver"].items(), key=lambda x: x[1]["MAE"])
meilleur_ete = min(resultats["Ete"].items(), key=lambda x: x[1]["MAE"])

print(f"\n✅ Meilleur modèle HIVER : {meilleur_hiver[0]} (MAE: {meilleur_hiver[1]['MAE']:.2f})")
print(f"✅ Meilleur modèle ÉTÉ   : {meilleur_ete[0]} (MAE: {meilleur_ete[1]['MAE']:.2f})")

# 6. RÉENTRAINEMENT FINAL ET SAUVEGARDE
print("\n========== RÉENTRAINEMENT SUR 100% DES DONNÉES ==========")

modele_final_hiver = meilleur_hiver[1]["pipeline"]
modele_final_ete = meilleur_ete[1]["pipeline"]

modele_final_hiver.fit(X, y_hiver)
modele_final_ete.fit(X, y_ete)

os.makedirs("models", exist_ok=True)
joblib.dump(modele_final_hiver, "models/modele_hiver.pkl")
joblib.dump(modele_final_ete, "models/modele_ete.pkl")

print("Modèles sauvegardés avec succès dans 'models/' !")