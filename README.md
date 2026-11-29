#  Mini projet 7 : Prédiction et Analyse de la Consommation Électrique des Foyers Tunisiens

<p align="center">

**Analyse de données • Machine Learning • Prédiction • Streamlit**

</p>

---

## Présentation du projet

Ce projet vise à analyser la consommation électrique des foyers tunisiens à partir des données collectées par une enquête, afin d'identifier les facteurs qui influencent la consommation d'électricité et de développer des modèles capables de la prédire.

Le système permet d'estimer la consommation électrique d'un foyer en hiver et en été, en fonction de ses caractéristiques, de ses équipements électriques et de ses habitudes de consommation.

Une application web développée avec **Streamlit** permet aux utilisateurs de renseigner leur profil et d'obtenir une estimation de leur consommation électrique ainsi que de leur facture.

---

## Objectifs

- Étudier les habitudes de consommation électrique des foyers tunisiens.
- Identifier les facteurs qui influencent la consommation électrique.
- Analyser l'influence des équipements électroménagers.
- Comparer différents algorithmes de Machine Learning.
- Développer des modèles de prédiction pour l'hiver et l'été.
- Estimer le coût de la consommation et de l'abonnement électrique.
- Proposer des conseils pour réduire la consommation énergétique.

---

## 📂 Structure du projet

```text
Projet_Consommation_Electrique/
│
├── data/
│   ├── reponses_enquete.xlsx
│   └── dataset_electricite.csv
│
├── models/
│   ├── modele_hiver.pkl
│   └── modele_ete.pkl
│
├── resultats/
│   └── Graphiques et résultats
│
├── src/
│   ├── nettoyage.py
│   ├── structure_donnees.py
│   └── prediction.py
│
├── app.py
├── README.md
├── requirements.txt
└── venv/
```

### 📁 Description des fichiers

| Fichier / dossier | Description |
|---|---|
| `data/` | Dataset utilisé pour l'analyse et l'entraînement. |
| `models/` | Modèles entraînés sauvegardés pour les prédictions hivernales et estivales. |
| `resultats/` | Graphiques, visualisations et résultats obtenus. |
| `src/` | Scripts Python du projet. |
| `nettoyage.py` | Nettoyage et préparation des données. |
| `structure_donnees.py` | Vérification de la structure et des caractéristiques du dataset. |
| `prediction.py` | Préparation des données, entraînement, comparaison et sauvegarde des modèles. |
| `app.py` | Interface web interactive développée avec Streamlit. |
| `requirements.txt` | Liste des dépendances Python et de leurs versions. |
| `venv/` | Environnement virtuel utilisé pendant le développement. |

---

## 📊 Dataset

Les données proviennent d'une enquête réalisée auprès de foyers tunisiens.

Le dataset contient des informations concernant :

- Les caractéristiques du logement.
- La superficie du logement.
- Le nombre de personnes dans le foyer.
- Le type de compteur électrique.
- Les équipements électroménagers.
- Les habitudes d'utilisation des équipements.
- Les habitudes d'économie d'énergie.
- Les factures d'électricité.
- La consommation électrique estimée en hiver et en été.

### Caractéristiques du dataset

| Caractéristique | Valeur |
|---|---|
| Nombre de foyers | 147 |
| Nombre de variables après nettoyage | 23 |
| Variables utilisées pour la prédiction | 14 |
| Cible hiver | `consommation_hiver_kwh` |
| Cible été | `consommation_ete_kwh` |

Les données sont préparées avant leur utilisation dans les modèles afin d'assurer leur cohérence et leur qualité.

---

## 🔎 Analyse exploratoire des données (EDA)

L'analyse exploratoire permet de mieux comprendre les données et les comportements des foyers.

Les analyses réalisées comprennent :

- Analyse descriptive des variables.
- Étude de la distribution des consommations.
- Comparaison entre consommation hivernale et estivale.
- Analyse de l'influence des équipements électriques.
- Étude des habitudes d'utilisation.
- Identification des valeurs atypiques.
- Visualisation des résultats à l'aide de graphiques.

Les résultats de ces analyses sont disponibles dans le dossier `resultats/`.

---

## 🤖 Machine Learning

### Préparation des données

Avant l'entraînement, les données sont préparées à travers les étapes suivantes :

- Sélection des variables explicatives.
- Séparation des variables numériques et catégorielles.
- Gestion des valeurs manquantes.
- Encodage des variables catégorielles.
- Standardisation des variables numériques.
- Transformation des variables cibles pour améliorer l'apprentissage des modèles.

### Variables utilisées

Les modèles utilisent les caractéristiques suivantes :

- Type de logement.
- Superficie.
- Nombre de personnes.
- Type de compteur.
- Chauffage électrique.
- Climatiseur.
- Chauffe-eau.
- Machine à laver.
- Lave-vaisselle.
- Four électrique.
- Fréquence d'utilisation du climatiseur.
- Fréquence d'utilisation de la machine à laver.
- Durée d'utilisation du chauffage en hiver.
- Habitudes d'économie d'énergie.

### Modèles étudiés

Plusieurs algorithmes sont comparés afin d'identifier ceux qui offrent les meilleures performances.

| Modèle | Description |
|---|---|
| Linear Regression | Modèle de régression linéaire de référence. |
| Ridge Regression | Régression avec régularisation. |
| Random Forest | Modèle basé sur plusieurs arbres de décision. |
| Gradient Boosting | Modèle d'apprentissage séquentiel basé sur des arbres. |

### Prédictions

Deux modèles distincts sont développés :

- **Modèle hiver** : estimation de la consommation électrique hivernale.
- **Modèle été** : estimation de la consommation électrique estivale.

Les modèles sélectionnés sont sauvegardés dans le dossier `models/` au format Pickle et chargés dans l'application Streamlit.

---

## 📈 Évaluation des modèles

Les modèles sont évalués à l'aide de métriques de régression permettant de mesurer la précision des prédictions.

| Métrique | Signification |
|---|---|
| MAE (Mean Absolute Error) | Erreur absolue moyenne entre les valeurs réelles et prédites. |
| RMSE (Root Mean Squared Error) | Mesure l'importance des erreurs en pénalisant davantage les erreurs élevées. |
| R² (Coefficient de détermination) | Mesure la capacité du modèle à expliquer la variation des données. |

La comparaison des modèles permet de sélectionner le modèle le plus adapté pour chaque saison.

Les résultats détaillés sont disponibles dans le dossier `resultats/`.

---

## 💻 Application web

L'application a été développée avec Streamlit afin de proposer une interface simple et accessible aux citoyens.

### Fonctionnalités

- Saisie des caractéristiques du logement.
- Choix du type de logement et du type de compteur.
- Sélection des équipements électriques.
- Saisie des habitudes d'utilisation.
- Estimation de la consommation en hiver.
- Estimation de la consommation en été.
- Estimation du coût de l'énergie consommée.
- Calcul du coût de l'abonnement électrique selon la puissance.
- Estimation des factures.
- Affichage de conseils pour économiser l'électricité.

### 💰 Estimation de la facture

L'application estime la facture à partir de la consommation prédite, du tarif indicatif du kWh et de la puissance électrique du compteur.

Elle distingue :

- Le coût de l'énergie consommée.
- Le coût de l'abonnement.
- Le montant total estimé.

Les estimations sont indicatives et peuvent différer des factures réelles en fonction des tarifs applicables et des autres frais éventuels.

---

## 🛠️ Technologies utilisées

| Technologie | Utilisation | Version |
|---|---|---|
| Python | Langage de programmation | Voir `requirements.txt` |
| Pandas | Manipulation et analyse des données | Voir `requirements.txt` |
| NumPy | Calcul numérique | Voir `requirements.txt` |
| Matplotlib | Visualisation des données | Voir `requirements.txt` |
| Seaborn | Visualisation statistique | Voir `requirements.txt` |
| Scikit-learn | Modélisation Machine Learning | Voir `requirements.txt` |
| Joblib | Sauvegarde et chargement des modèles | Voir `requirements.txt` |
| Streamlit | Développement de l'application web | Voir `requirements.txt` |

Les versions exactes des bibliothèques sont enregistrées dans le fichier `requirements.txt`.

---

## ⚙️ Installation

### 1. Cloner le dépôt GitHub

```bash
git clone https://github.com/GhanmiMolka/Projet_Prediction_Consommation_Electrique.git
```

### 2. Accéder au dossier du projet

```bash
cd Projet_Consommation_Electrique
```

### 3. Créer un environnement virtuel

```bash
python -m venv venv
```

### 4. Activer l'environnement virtuel

Sous Windows PowerShell :

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## ▶️ Exécution

### Vérification de la structure des données

```bash
python src/structure_donnees.py
```

### Nettoyage des données

```bash
python src/nettoyage.py
```

### Entraînement et comparaison des modèles

```bash
python src/prediction.py
```

Cette commande permet de préparer les données, entraîner les modèles, comparer leurs performances et sauvegarder les modèles retenus.

### Lancement de l'application

```bash
streamlit run app.py
```

L'application s'ouvre dans le navigateur et permet d'effectuer des prédictions à partir des informations saisies.

---

## 📦 Génération des dépendances

Pour générer ou mettre à jour le fichier `requirements.txt` à partir de l'environnement Python actif :

```bash
pip freeze > requirements.txt
```

Pour afficher la version de Python :

```bash
python --version
```

Pour afficher les versions des bibliothèques installées :

```bash
pip show pandas numpy matplotlib seaborn scikit-learn joblib streamlit
```

---

## 👥 Équipe du projet

Projet académique réalisé dans le cadre de Mini projet 7 : Programmation avancée avec Python 

- **Membre :** Ghanmi Molka


---

## 🔮 Perspectives d'amélioration

- Collecter davantage de données afin d'améliorer la généralisation des modèles.
- Tester de nouveaux algorithmes de prédiction.
- Améliorer la précision des estimations.
- Ajouter de nouvelles fonctionnalités à l'application.
- Intégrer des données réelles de consommation sur plusieurs périodes.
- Déployer l'application en ligne pour permettre son utilisation à distance.

---

## 📌 Conclusion

Ce projet associe l'analyse de données, le Machine Learning et le développement web pour étudier et prédire la consommation électrique des foyers tunisiens.

Il offre une solution permettant d'estimer la consommation électrique selon les caractéristiques du logement et les habitudes des habitants, tout en proposant une estimation de la facture et des conseils pour favoriser les économies d'énergie.

---

<p align="center">

⚡ **Comprendre sa consommation pour mieux économiser l'énergie.**

</p>
