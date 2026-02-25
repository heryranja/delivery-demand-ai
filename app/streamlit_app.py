import sys
import os

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

import streamlit as st
import pandas as pd
from src.llm_assistant import ask_llm
from src.preprocessing import prepare_data
from src.visualization import create_heatmap, plot_monthly_trend

# ======================
# LOAD DATA
# ======================
DATA_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "data", "all_data.csv")
)
df = pd.read_csv(DATA_PATH)
df = prepare_data(df)

st.header("🚚 SERVICE POUR VOUS 🚚")
# ======================
# HEATMAP
# ======================
st.subheader("📍 CARTE DE VISUALISATION")
city_demand = (
    df.groupby("zone")["Quantity Ordered"]
    .sum()
    .reset_index()
)
coords = {
    "Dallas (TX)": [32.7767,-96.7970],
    "Boston (MA)": [42.3601,-71.0589],
    "Los Angeles (CA)": [34.0522,-118.2437],
    "Seattle (WA)": [47.6062,-122.3321],
    "New York City (NY)": [40.7128,-74.0060],
    "Atlanta (GA)": [33.7490,-84.3880],
    "Portland (OR)": [45.5152,-122.6784]
}
city_demand["coords"] = city_demand["zone"].map(coords)
city_demand = city_demand.dropna()
map_object = create_heatmap(city_demand)
st.components.v1.html(
    map_object._repr_html_(),
    height=500
)
# ======================
# TEMPORAL TREND
# ======================
st.header("📈 PROGRESSION DU MOIS")

fig = plot_monthly_trend(df)
st.pyplot(fig)
# ======================
# LLM ASSISTANT
# ======================
st.subheader("🤖 Vous voulez nous demande une assistance? ")
question = st.text_input("Pose ta question sur la demande :")
if question:
    with st.spinner("Analyse en cours..."):
        answer = ask_llm(question, df)
    st.success("Réponse :")
    st.write(answer)