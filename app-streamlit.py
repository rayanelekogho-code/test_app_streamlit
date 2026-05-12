import streamlit as st
import time
from datetime import date

st.title("Calculateur")

a = st.number_input("Nombre A", value=0.0)
b = st.number_input("Nombre B", value=0.0)  
operation = st.selectbox("Operation", ["+", "-", "*", "/"])

if st.button("Calculer"):
    if operation == "+":
        resultat = a + b
    elif operation == "-":
        resultat = a - b
    elif operation == "*":
        resultat = a * b
    elif operation == "/" and b != 0:
        resultat = a / b
    else:
        st.error("Division par zero !")
        resultat = None 
    with st.spinner("Calcule en cours..."):
            time.sleep(2)
    st.success("Calcule terminé !")
    if resultat is not None:
        st.metric("Resultat", f"{resultat:.2f}")

#SIDEBAR
st.sidebar.title("Menu")
choix = st.sidebar.selectbox("Page", ["Accueill", "Notes"])
nom = st.sidebar.text_input("Votre nom")



# Titre de l'application
st.title("📚 Formulaire Étudiant")

# Formulaire
with st.form("form_etudiant"):

    st.subheader("Informations personnelles")

    nom = st.text_input("Nom")
    prenom = st.text_input("Prénom")

    age = st.number_input(
        "Âge",
        min_value=16,
        max_value=100,
        step=1
    )

    sexe = st.radio(
        "Sexe",
        ["Homme", "Femme", "Autre"]
    )

    date_naissance = st.date_input(
        "Date de naissance",
        min_value=date(1950, 1, 1),
        max_value=date.today()
    )

    email = st.text_input("Adresse Email")

    st.subheader("Informations académiques")

    filiere = st.selectbox(
        "Filière",
        [
            "Informatique",
            "Mathématiques",
            "Physique",
            "Économie",
            "Gestion"
        ]
    )

    niveau = st.selectbox(
        "Niveau d'étude",
        [
            "Licence 1",
            "Licence 2",
            "Licence 3",
            "Master 1",
            "Master 2"
        ]
    )

    photo = st.file_uploader(
        "Photo de l'étudiant",
        type=["png", "jpg", "jpeg"]
    )

    submit = st.form_submit_button("Enregistrer")

# Traitement après soumission
if submit:

    st.success("✅ Formulaire envoyé avec succès !")

    st.write("### Informations enregistrées")

    st.write(f"**Nom :** {nom}")
    st.write(f"**Prénom :** {prenom}")
    st.write(f"**Âge :** {age}")
    st.write(f"**Sexe :** {sexe}")
    st.write(f"**Date de naissance :** {date_naissance}")
    st.write(f"**Email :** {email}")
    st.write(f"**Filière :** {filiere}")
    st.write(f"**Niveau :** {niveau}")

    if photo is not None:
        st.image(photo, caption="Photo de l'étudiant", width=200)