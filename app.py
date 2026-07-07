import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración
st.set_page_config(
    page_title="Predicción de Enfermedades",
    layout="wide"
)

st.title("Dashboard Analítico - Predicción de Enfermedades")

# Cargar datos
df = pd.read_csv("dataset_personal.csv")


# =========================
# VISUALIZACIÓN 1: KPI
# =========================

st.subheader("Indicadores principales")

tasa = df["Diagnostico"].mean() * 100

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Tasa de riesgo de enfermedad",
        f"{tasa:.2f}%"
    )

with col2:
    st.metric(
        "Total de pacientes",
        len(df)
    )

with col3:
    st.metric(
        "Pacientes con riesgo",
        int(df["Diagnostico"].sum())
    )


# =========================
# VISUALIZACIÓN 2: BARRAS
# =========================

st.subheader("Riesgo de enfermedad según actividad física")

barras = df.groupby(
    "Actividad_Fisica"
)["Diagnostico"].mean().reset_index()

barras["Diagnostico"] = barras["Diagnostico"] * 100


fig1 = px.bar(
    barras,
    x="Actividad_Fisica",
    y="Diagnostico",
    title="Porcentaje de riesgo según actividad física",
    labels={
        "Diagnostico":"Riesgo (%)",
        "Actividad_Fisica":"Actividad Física"
    }
)

st.plotly_chart(fig1, use_container_width=True)



# =========================
# VISUALIZACIÓN 3: HISTOGRAMA
# =========================

st.subheader("Distribución del nivel de glucosa")

fig2 = px.histogram(
    df,
    x="Glucosa",
    nbins=30,
    title="Distribución de glucosa"
)

st.plotly_chart(fig2, use_container_width=True)



# =========================
# VISUALIZACIÓN 4: HEATMAP
# =========================

st.subheader("Mapa de correlación entre variables clínicas")

corr = df.corr(numeric_only=True)

fig3 = px.imshow(
    corr,
    text_auto=True,
    color_continuous_scale="RdBu",
    aspect="auto",
    title="Correlación de variables"
)

fig3.update_layout(
    width=1000,
    height=800
)

st.plotly_chart(fig3, use_container_width=True)
