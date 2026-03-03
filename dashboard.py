import streamlit as st
import requests

st.title("Disaster Preparedness System")

disaster = st.selectbox("Disaster", ["earthquake", "fire", "flood"])
location = st.selectbox("Location", ["classroom", "lab", "hostel"])
phase = st.selectbox("Phase", ["prepare", "during", "after"])

if st.button("Run Drill"):
    response = requests.post(
        "http://127.0.0.1:5000/simulate",
        json={
            "disaster": disaster,
            "location": location,
            "phase": phase
        }
    )
    st.json(response.json())