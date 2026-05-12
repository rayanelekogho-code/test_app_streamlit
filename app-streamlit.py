import streamlit as st
import time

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