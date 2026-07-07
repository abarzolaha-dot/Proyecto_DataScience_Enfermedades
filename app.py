
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Predicción de Enfermedades",
    layout="wide"
)

st.title("Dashboard Analítico - Predicción de Enfermedades")

df = pd.read_csv("dataset_personal.csv")

tasa = df["Diagnostico"].mean() * 100

st.metric(
    "Tasa de riesgo de enfermedad",
    f"{tasa:.2f}%"
)

st.write("Total de pacientes:", len(df))

fig = px.histogram(
    df,
    x="Glucosa",
    title="Distribución de Glucosa"
)

st.plotly_chart(fig)
