import requests
import streamlit as st

st.set_page_config(page_title="Housing API", page_icon="🏠")
st.title("API Prédiction prix maison")

api_url = st.sidebar.text_input("URL de l'API", value="http://localhost:8000").rstrip("/")

if st.sidebar.button("Vérifier la connexion"):
    try:
        r = requests.get(f"{api_url}/health", timeout=5)
        st.sidebar.success(r.json())
    except Exception as e:
        st.sidebar.error(f"Erreur : {e}")

col1, col2 = st.columns(2)
with col1:
    med_inc = st.number_input("Revenu médian", value=8.3)
    house_age = st.number_input("Âge moyen des logements", value=41.0)
    ave_rooms = st.number_input("Nombre moyen de pièces", value=6.9)
    ave_bedrms = st.number_input("Nombre moyen de chambres", value=1.0)
with col2:
    population = st.number_input("Population du quartier", value=322.0)
    ave_occup = st.number_input("Occupation moyenne", value=2.5)
    latitude = st.number_input("Latitude", value=37.88)
    longitude = st.number_input("Longitude", value=-122.23)

if st.button("Prédire", type="primary"):
    payload = {
        "MedInc": med_inc,
        "HouseAge": house_age,
        "AveRooms": ave_rooms,
        "AveBedrms": ave_bedrms,
        "Population": population,
        "AveOccup": ave_occup,
        "Latitude": latitude,
        "Longitude": longitude,
    }
    try:
        r = requests.post(f"{api_url}/predict", json=payload, timeout=10)
        r.raise_for_status()
        result = r.json()["predicted_house_value"]
        st.success(f"Valeur prédite : {result}")
    except Exception as e:
        st.error(f"Erreur : {e}")
