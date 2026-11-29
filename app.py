import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# CONFIGURATION DE LA PAGE
st.set_page_config(
    page_title="ÉcoPrédict",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CHARGEMENT DES MODÈLES
@st.cache_resource
def charger_modeles():
    try:
        return joblib.load("models/modele_hiver.pkl"), joblib.load("models/modele_ete.pkl")
    except FileNotFoundError:
        return None, None

modele_hiver, modele_ete = charger_modeles()

# NAVIGATION DANS LA BARRE LATÉRALE
with st.sidebar:
    st.title("⚡ ÉcoPrédict")
    st.markdown("Votre assistant pour mieux consommer l'électricité.")
    st.divider()
    
    page = st.radio(
        "Navigation",
        ["🏠 Estimation", "💡 Conseils & Économies", "ℹ️ À propos"]
    )
    
    st.divider()
    st.caption("© 2026 ÉcoPrédict. Un service pour les citoyens.")

if modele_hiver is None or modele_ete is None:
    st.error("❌ L'application n'est pas prête. Veuillez contacter l'administrateur.")
    st.stop()

# PAGE 1 : ESTIMATION
if page == "🏠 Estimation":
    st.title("⚡ Estimez votre consommation et votre facture")
    st.write("Renseignez les caractéristiques de votre logement pour découvrir votre consommation estimée et le montant de vos factures bimestrielles.")

    tab1, tab2, tab3 = st.tabs(["🏠 Logement", "🔌 Équipements", "📅 Habitudes"])

    with tab1:
        st.subheader("Informations générales")
        colonne1, colonne2 = st.columns(2)
        with colonne1:
            region = st.selectbox("Région", ["Ariana", "Tunis", "Ben Arous", "Manouba", "Nabeul", "Sousse", "Monastir", "Sfax", "Bizerte", "Autre"])
            type_logement = st.selectbox("Type de logement", ["Appartement", "Maison individuelle", "Maison traditionnelle"])
        with colonne2:
            superficie = st.number_input("Superficie (m²)", min_value=10, max_value=1000, value=100)
            nombre_personnes = st.number_input("Nombre de personnes", min_value=1, max_value=20, value=4)
        
        type_compteur = st.radio("Type de compteur", ["Ancien", "Nouveau", "Je ne sais pas"], horizontal=True)

    with tab2:
        st.subheader("Équipements électriques")
        col1, col2, col3 = st.columns(3)
        with col1:
            chauffage_electrique = st.toggle("Chauffage électrique", value=False)
            climatiseur = st.toggle("Climatiseur", value=False)
        with col2:
            chauffe_eau = st.toggle("Chauffe-eau électrique", value=True)
            machine_laver = st.toggle("Machine à laver", value=True)
        with col3:
            lave_vaisselle = st.toggle("Lave-vaisselle", value=False)
            four_electrique = st.toggle("Four électrique", value=True)

    with tab3:
        st.subheader("Vos habitudes de consommation")
        col1, col2 = st.columns(2)
        with col1:
            frequence_climatiseur = st.select_slider(
                "Fréquence d'utilisation de la climatisation en été",
                options=["Jamais", "Rarement", "Quelques heures", "Plusieurs heures", "Toute la journée"]
            )
            frequence_machine_laver = st.select_slider(
                "Machine à laver par semaine",
                options=["Jamais", "1 fois", "2 fois", "3 fois ou plus"]
            )
        with col2:
            heures_chauffage_hiver = st.select_slider(
                "Heures de chauffage par jour en hiver",
                options=["Jamais", "Moins de 2 heures", "De 2 à 4 heures", "De 4 à 8 heures", "Plus de 8 heures"]
            )
            habitudes_economie = st.select_slider(
                "Vos habitudes d'économie d'énergie",
                options=["Jamais", "Rarement", "Parfois", "Souvent", "Toujours"]
            )

    st.divider()
    st.subheader("⚙️ Paramètres de facturation (STEG)")
    
    col_fact1, col_fact2 = st.columns(2)
    with col_fact1:
        # Puissance par défaut 6 kVA
        puissance_kva = st.number_input("Puissance souscrite (kVA)", min_value=1, max_value=20, value=6, step=1, help="Généralement 4 kVA pour un petit appartement, 6 kVA pour un logement de 70 à 100 m².")
    with col_fact2:
        # Prix du kWh modifiable (par défaut 0.280 DT)
        prix_kwh = st.number_input("Prix du kWh (DT)", min_value=0.050, max_value=1.000, value=0.280, step=0.010, format="%.3f", help="Tarif STEG standard. Vous pouvez le modifier si vous êtes dans une autre tranche.")

    # Conversion des booléens en texte pour le modèle
    chauffage_electrique_txt = "Oui" if chauffage_electrique else "Non"
    climatiseur_txt = "Oui" if climatiseur else "Non"
    chauffe_eau_txt = "Oui" if chauffe_eau else "Non"
    machine_laver_txt = "Oui" if machine_laver else "Non"
    lave_vaisselle_txt = "Oui" if lave_vaisselle else "Non"
    four_electrique_txt = "Oui" if four_electrique else "Non"

    map_clim = {
        "Jamais": "Jamais", "Rarement": "Rarement", 
        "Quelques heures": "Quelques heures par jour", 
        "Plusieurs heures": "Plusieurs heures par jour", 
        "Toute la journée": "Toute la journée ou presque"
    }
    map_chauffage = {
        "Jamais": "Jamais", "Moins de 2 heures": "Moins de 2 heures", 
        "De 2 à 4 heures": "De 2 à 4 heures", "De 4 à 8 heures": "De 4 à 8 heures", 
        "Plus de 8 heures": "Plus de 8 heures"
    }

    st.markdown("<br>", unsafe_allow_html=True)
    _, col_btn, _ = st.columns([1, 2, 1])
    with col_btn:
        predict_btn = st.button("🚀 Estimer ma facture", use_container_width=True, type="primary")

    if predict_btn:
        donnees = pd.DataFrame([{
            "type_logement": type_logement, "superficie": superficie,
            "nombre_personnes": nombre_personnes, "type_compteur": type_compteur,
            "chauffage_electrique": chauffage_electrique_txt, "climatiseur": climatiseur_txt,
            "chauffe_eau": chauffe_eau_txt, "machine_laver": machine_laver_txt,
            "lave_vaisselle": lave_vaisselle_txt, "four_electrique": four_electrique_txt,
            "frequence_climatiseur": map_clim[frequence_climatiseur], 
            "frequence_machine_laver": frequence_machine_laver,
            "heures_chauffage_hiver": map_chauffage[heures_chauffage_hiver], 
            "habitudes_economie": habitudes_economie
        }])

        # 1. Prédiction de la consommation MENSUELLE par le modèle
        pred_hiver_mensuel = np.expm1(modele_hiver.predict(donnees)[0])
        pred_ete_mensuel = np.expm1(modele_ete.predict(donnees)[0])

        # 2. Ajustements physiques (sur la base mensuelle)
        if chauffage_electrique_txt == "Non":
            pred_hiver_mensuel = min(pred_hiver_mensuel, 100)
        else:
            if map_chauffage[heures_chauffage_hiver] in ["Plus de 8 heures", "De 4 à 8 heures"]:
                pred_hiver_mensuel += 250
            elif map_chauffage[heures_chauffage_hiver] == "De 2 à 4 heures":
                pred_hiver_mensuel += 120
            else:
                pred_hiver_mensuel += 50

        if climatiseur_txt == "Non":
            pred_ete_mensuel = min(pred_ete_mensuel, 100)
        else:
            if map_clim[frequence_climatiseur] in ["Toute la journée ou presque", "Plusieurs heures par jour"]:
                pred_ete_mensuel += 300
            elif map_clim[frequence_climatiseur] == "Quelques heures par jour":
                pred_ete_mensuel += 150
            else:
                pred_ete_mensuel += 50

        if chauffe_eau_txt == "Oui":
            pred_hiver_mensuel += 60
            pred_ete_mensuel += 50

        if habitudes_economie in ["Souvent", "Toujours"]:
            pred_hiver_mensuel *= 0.9
            pred_ete_mensuel *= 0.9

        pred_hiver_mensuel = max(30, pred_hiver_mensuel)
        pred_ete_mensuel = max(25, pred_ete_mensuel)

        # 3. Calcul de la facture BIMESTRIELLE (2 mois)
        conso_hiver_bimestre = pred_hiver_mensuel * 2
        conso_ete_bimestre = pred_ete_mensuel * 2
        
        # Abonnement : 0.7 DT par kVA par mois, donc pour 2 mois = 2 * 0.7 * kVA = 1.4 * kVA
        abonnement_bimestre = 2 * 0.7 * puissance_kva
        
        # Facture totale = (Consommation bimestre * prix kWh) + Abonnement bimestre
        facture_hiver = (conso_hiver_bimestre * prix_kwh) + abonnement_bimestre
        facture_ete = (conso_ete_bimestre * prix_kwh) + abonnement_bimestre

        # Affichage
        st.divider()
        st.header("📊 Vos résultats")
        
        st.markdown("### ❄️ Hiver")
        col_h1, col_h2, col_h3 = st.columns(3)
        col_h1.metric("Consommation Mensuelle", f"{pred_hiver_mensuel:.1f} kWh")
        col_h2.metric("Consommation Bimestrielle (2 mois)", f"{conso_hiver_bimestre:.1f} kWh")
        col_h3.metric("Facture Estimée (2 mois)", f"{facture_hiver:.2f} DT")

        st.markdown("### ☀️ Été")
        col_e1, col_e2, col_e3 = st.columns(3)
        col_e1.metric("Consommation Mensuelle", f"{pred_ete_mensuel:.1f} kWh")
        col_e2.metric("Consommation Bimestrielle (2 mois)", f"{conso_ete_bimestre:.1f} kWh")
        col_e3.metric("Facture Estimée (2 mois)", f"{facture_ete:.2f} DT")

        st.info(
            f"💡 **Détail de la facture :** Pour un bimestre, vous payez un abonnement de "
            f"**{abonnement_bimestre:.2f} DT** (soit 1.4 DT x {puissance_kva} kVA), auquel s'ajoute "
            f"le coût de votre consommation au tarif de {prix_kwh:.3f} DT/kWh."
        )

# PAGE 2 : CONSEILS
elif page == "💡 Conseils & Économies":
    st.title("💡 Conseils pour faire des économies")
    st.write("Découvrez des astuces simples pour réduire votre consommation d'électricité et alléger vos factures.")
    
    st.subheader("❄️ En hiver")
    st.write("- **Baissez le chauffage** : 1°C de moins peut réduire votre facture de 7%.")
    st.write("- **Isolez vos fenêtres** : Utilisez des rideaux épais ou des joints pour empêcher l'air froid d'entrer.")
    st.write("- **Programmez votre chauffe-eau** : Ne le laissez pas allumé 24h/24.")
    
    st.subheader("☀️ En été")
    st.write("- **Réglez votre climatiseur à 26°C** : C'est la température idéale pour un bon confort sans surconsommer.")
    st.write("- **Fermez les volets** en journée pour garder la fraîcheur.")
    st.write("- **Entretenez votre climatiseur** : Un filtre propre fait consommer moins d'énergie.")
    
    st.subheader("🔌 Toujours ")
    st.write("- **Débranchez les appareils en veille** (TV, box internet...).")
    st.write("- **Privilégiez les ampoules LED**.")
    st.write("- **Utilisez des programmes courts** pour la machine à laver et le lave-vaisselle.")

# PAGE 3 : À PROPOS
elif page == "ℹ️ À propos":
    st.title("ℹ️ À propos de cette application")
    
    st.markdown("""
    ### Notre mission
    **ÉcoPrédict** est une application citoyenne conçue pour vous aider à mieux comprendre 
    et à maîtriser votre consommation d'électricité. En Tunisie, l'énergie est une ressource précieuse, 
    et chaque foyer peut agir à son niveau pour la préserver.

    ### Comment ça marche ?
    En fonction des informations que vous fournissez (superficie de votre logement, équipements, habitudes), 
    l'application compare votre profil à ceux de milliers d'autres foyers tunisiens pour estimer vos 
    futures factures d'électricité. 
    
    **Vous n'avez rien à installer, et aucune donnée personnelle n'est enregistrée.**

    ### Pourquoi cette application ?
    - Pour vous aider à **anticiper vos factures** avant même de les recevoir.
    - Pour vous donner des **conseils personnalisés** afin de réduire votre empreinte énergétique.
    - Pour **sensibiliser** les citoyens aux enjeux de la transition énergétique en Tunisie.

    """)

    st.divider()
    st.caption("ÉcoPrédict © 2026 - Développé pour les citoyens tunisiens.")