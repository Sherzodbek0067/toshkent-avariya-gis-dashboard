import streamlit as st
import folium
import pandas as pd
from folium.plugins import HeatMap
from streamlit_folium import st_folium

st.set_page_config(page_title="Crime Heatmap GIS", layout="wide")
st.markdown("""
# 🚨 Crime Heatmap GIS Dashboard
Toshkent hududlari bo‘yicha jinoyat turlari, xavf darajasi va heatmap tahlili.
""")

if "extra_data" not in st.session_state:
    st.session_state.extra_data = []

data = [
    ["Chilonzor", 41.2856, 69.2034, "O‘g‘rilik", "Yuqori"],
    ["Yunusobod", 41.3275, 69.2817, "Firibgarlik", "O‘rta"],
    ["Shayxontohur", 41.2995, 69.2401, "Bezovtalik", "Past"],
    ["Mirzo Ulug‘bek", 41.3400, 69.3370, "O‘g‘rilik", "Yuqori"],
    ["Markaz", 41.3111, 69.2797, "Yo‘l hodisasi", "O‘rta"],
]

st.sidebar.markdown("## ➕ Yangi hodisa qo‘shish")

new_hudud = st.sidebar.text_input("Hudud nomi")
new_lat = st.sidebar.number_input("Latitude", value=41.3111)
new_lon = st.sidebar.number_input("Longitude", value=69.2797)

new_turi = st.sidebar.selectbox(
    "Yangi jinoyat turi",
    ["O‘g‘rilik", "Firibgarlik", "Bezovtalik", "Yo‘l hodisasi"]
)

new_daraja = st.sidebar.selectbox(
    "Yangi xavf darajasi",
    ["Past", "O‘rta", "Yuqori"]
)

if st.sidebar.button("Hodisani qo‘shish"):
    st.session_state.extra_data.append(
        [new_hudud, new_lat, new_lon, new_turi, new_daraja]
    )
    st.sidebar.success("Yangi hodisa qo‘shildi")
    st.rerun()
    
data = data + st.session_state.extra_data

df = pd.DataFrame(
    data,
    columns=["Hudud", "Lat", "Lon", "Turi", "Daraja"]
)

crime_filter = st.sidebar.selectbox(
    "Jinoyat turini tanlang",
    ["Barchasi"] + list(df["Turi"].unique())
)
level_filter = st.sidebar.selectbox(
    "Xavf darajasi",
    ["Barchasi"] + list(df["Daraja"].unique())
)
filtered_df = df

if crime_filter != "Barchasi":
    filtered_df = filtered_df[filtered_df["Turi"] == crime_filter]

if level_filter != "Barchasi":
    filtered_df = filtered_df[filtered_df["Daraja"] == level_filter]

if crime_filter != "Barchasi":
    filtered_df = filtered_df[filtered_df["Turi"] == crime_filter]

if level_filter != "Barchasi":
    filtered_df = filtered_df[filtered_df["Daraja"] == level_filter]

m = folium.Map(
    location=[41.3111, 69.2797],
    zoom_start=11
)

for _, row in filtered_df.iterrows():

    color = "green"

    if row["Daraja"] == "Yuqori":
        color = "red"

    elif row["Daraja"] == "O‘rta":
        color = "orange"

    folium.Marker(
        [row["Lat"], row["Lon"]],
        popup=f"""
        <b>{row['Hudud']}</b><br>
        {row['Turi']}<br>
        {row['Daraja']}
        """,
        icon=folium.Icon(color=color)
    ).add_to(m)

heat_data = filtered_df[["Lat", "Lon"]].values.tolist()

HeatMap(heat_data).add_to(m)

st_folium(m, width=1200, height=600)
st.metric("Jami hodisalar", len(filtered_df))
st.metric("Yuqori xavf", len(filtered_df[filtered_df["Daraja"] == "Yuqori"]))
st.metric("Hududlar soni", filtered_df["Hudud"].nunique())

st.subheader("Statistika")

st.dataframe(filtered_df)

st.subheader("Jinoyat turlari bo‘yicha statistika")

chart_data = filtered_df["Turi"].value_counts()

st.bar_chart(chart_data)