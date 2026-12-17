
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Gunbound Ranking", layout="wide")
st.title("🏆 Gunbound Ranking")

df = pd.read_csv("ranking_gunbound.csv")
df["Posicion"] = pd.to_numeric(df["Posicion"])
df = df.sort_values("Posicion")

st.metric("Jugadores", len(df))
st.metric("GP del líder", f'{df.iloc[0]["GP"]:,}')

top15 = df.head(15).sort_values("GP")

fig = px.bar(
    top15,
    x="GP",
    y="Name",
    orientation="h",
    color="GP",
    color_continuous_scale="Blues",
    text="GP",
    title="Top 15 jugadores por GP"
)

fig.update_layout(yaxis_title="", xaxis_title="GP")
st.plotly_chart(fig, use_container_width=True)

df["Diferencia GP"] = df["GP"].diff(-1)
st.subheader("Diferencias entre posiciones")
st.dataframe(df.head(15), hide_index=True)
