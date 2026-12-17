
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Gunbound Ranking", layout="wide")

st.title("🏆 Gunbound Ranking")

df = pd.read_csv("ranking_gunbound.csv")
df["Posicion"] = pd.to_numeric(df["Posicion"])
df = df.sort_values("Posicion")

col1, col2 = st.columns(2)
col1.metric("Jugadores", len(df))
col2.metric("GP del líder", f'{df.iloc[0]["GP"]:,}')

top_n = st.selectbox("Mostrar ranking", [5, 10, 15], index=1)

top = df.head(top_n).sort_values("GP")

fig = px.bar(
    top,
    x="GP",
    y="Name",
    orientation="h",
    text="GP",
    color="GP",
    color_continuous_scale="Blues"
)

fig.update_traces(
    texttemplate="%{text:,.0f}",
    textfont_size=18
)

fig.update_layout(
    height=750,
    yaxis_title="",
    xaxis_title="GP",
    font=dict(size=16),
    showlegend=False
)

st.plotly_chart(fig, use_container_width=True)

df["Diferencia GP"] = df["GP"].diff(-1)
st.subheader("Diferencias entre posiciones")
st.dataframe(df.head(top_n), hide_index=True)
