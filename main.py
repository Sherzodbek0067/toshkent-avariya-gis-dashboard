import streamlit as st
import folium
from folium.plugins import HeatMap
from streamlit_folium import st_folium

st.set_page_config(page_title="Toshkent GIS xaritasi", layout="wide")

st.title("Toshkent GIS xaritasi")

joylar = {
    "Toshkent markazi": [41.3111, 69.2797],
    "Yunusobod": [41.3275, 69.2817],
    "Chilonzor": [41.2856, 69.2034],
    "Shayxontohur": [41.2995, 69.2401],
    "Mirzo Ulug'bek": [41.3400, 69.3370]
}

tanlangan_joy = st.selectbox("Joyni tanlang:", list(joylar.keys()))
markaz = joylar[tanlangan_joy]

m = folium.Map(
    location=markaz,
    zoom_start=11,
    tiles="OpenStreetMap"
)

for nom, koordinata in joylar.items():
    folium.Marker(
        koordinata,
        popup=nom,
        tooltip=nom
    ).add_to(m)

heat_data = [
    [41.3111, 69.2797],
    [41.3275, 69.2817],
    [41.2856, 69.2034],
    [41.2995, 69.2401],
    [41.3400, 69.3370]
]

HeatMap(heat_data).add_to(m)

map_data = st_folium(m, width=1000, height=600)

if map_data and map_data["last_clicked"]:
    lat = map_data["last_clicked"]["lat"]
    lon = map_data["last_clicked"]["lng"]

    st.write("Tanlangan koordinata:")
    st.write(f"Latitude: {lat}")
    st.write(f"Longitude: {lon}")