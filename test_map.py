import streamlit as st
import folium
from streamlit_folium import st_folium

st.title("Test xarita")

m = folium.Map(
    location=[41.3111, 69.2797],
    zoom_start=11
)

st_folium(m, width=700, height=500)