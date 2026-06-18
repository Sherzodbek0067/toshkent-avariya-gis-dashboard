import streamlit as st
import folium
import pandas as pd
from folium import LatLngPopup
from folium import LayerControl
from streamlit_folium import st_folium
from folium.plugins import MarkerCluster, HeatMap, Fullscreen

st.set_page_config(layout="wide")

st.title("🚗 Toshkent Avariya GIS Dashboard")
st.write("Dashboard ishlayapti")

# Xarita
m = folium.Map(
    location=[41.3111, 69.2797],
    zoom_start=11
)

m.add_child(LatLngPopup())
marker_cluster = folium.FeatureGroup(
    name="Avariya nuqtalari"
).add_to(m)

Fullscreen().add_to(m)

# CSV faylni o'qish
df = pd.read_csv("accidents.csv")

# Filterlar
st.sidebar.title("Filtrlar")
daraja_filter = st.sidebar.selectbox(
    "Xavf darajasi",
    ["Hammasi", "Yuqori", "Orta", "Past"]
)

turi_filter = st.sidebar.selectbox(
    "Avariya turi",
    ["Hammasi"] + list(df["Turi"].unique())
)
hudud_filter = st.sidebar.selectbox(
    "Hudud",
    ["Hammasi"] + list(df["Hudud"].unique())
)
filtered_df = df.copy()

if daraja_filter != "Hammasi":
    filtered_df = filtered_df[
        filtered_df["Daraja"] == daraja_filter
    ]

if turi_filter != "Hammasi":
    filtered_df = filtered_df[
        filtered_df["Turi"] == turi_filter
    ]
if hudud_filter != "Hammasi":
    filtered_df = filtered_df[
        filtered_df["Hudud"] == hudud_filter
    ]
# Markerlar
for _, district in filtered_df.iterrows():

    if district["Daraja"] == "Yuqori":
        color = "red"
    elif district["Daraja"] == "Orta":
        color = "orange"
    else:
        color = "green"

    folium.CircleMarker(
        location=[district["Lat"], district["Lon"]],
        radius=10,
        color=color,
        fill=True,
        fill_color=color,
        fill_opacity=0.8,
        tooltip=district["Hudud"],
        popup=f"""
Hudud: {district['Hudud']}
Daraja: {district['Daraja']}
Lat: {district['Lat']}
Lon: {district['Lon']}
"""
    ).add_to(marker_cluster)
heat_layer = folium.FeatureGroup(
    name="HeatMap"
).add_to(m)
# HeatMap
heat_data = filtered_df[["Lat", "Lon"]].values.tolist()

if len(heat_data) > 0:
   HeatMap(
    heat_data,
    radius=40,
    blur=25,
    min_opacity=0.5
).add_to(heat_layer) 
# Legend
legend_html = """
<div style="
position: fixed;
bottom: 50px;
left: 50px;
width: 180px;
height: 110px;
background-color: white;
border:2px solid grey;
z-index:9999;
padding:10px;
">
<b>Xavf darajalari</b><br>
🔴 Yuqori<br>
🟠 Orta<br>
🟢 Past
</div>
"""

m.get_root().html.add_child(
    folium.Element(legend_html)
)
LayerControl().add_to(m)
# Xarita
st_folium(
    m,
    width=1200,
    height=600
)

# KPI
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Jami",
    len(filtered_df)
)

col2.metric(
    "Yuqori",
    len(filtered_df[
        filtered_df["Daraja"] == "Yuqori"
    ])
)

col3.metric(
    "Orta",
    len(filtered_df[
        filtered_df["Daraja"] == "Orta"
    ])
)

col4.metric(
    "Past",
    len(filtered_df[
        filtered_df["Daraja"] == "Past"
    ])
)

# Eng xavfli hudud
if not filtered_df.empty:

    top_district = (
        filtered_df["Hudud"]
        .value_counts()
        .idxmax()
    )

    st.warning(
        f"⚠️ Eng xavfli hudud: {top_district}"
    )

# Jadval
st.subheader("Avariyalar jadvali")
st.dataframe(filtered_df)

# Darajalar statistikasi
st.subheader("Xavf darajalari statistikasi")

st.bar_chart(
    filtered_df["Daraja"].value_counts()
)

# Hududlar statistikasi
st.subheader(
    "Hududlar bo'yicha avariyalar"
)

district_stats = (
    filtered_df.groupby("Hudud")
    .size()
    .sort_values(ascending=False)
)

st.bar_chart(district_stats)

# Pie chart
st.subheader("Xavf darajalari ulushi")

st.pyplot(
    filtered_df["Daraja"].value_counts().plot.pie(
        autopct="%1.1f%%",
        figsize=(5, 5)
    ).figure
)
st.subheader("TOP-5 xavfli hudud")

top5 = (
    filtered_df["Hudud"]
    .value_counts()
    .head(5)
)

st.bar_chart(top5)
# CSV yuklab olish
st.download_button(
    "📥 CSV yuklab olish",
    filtered_df.to_csv(index=False),
    file_name="avariyalar.csv",
    mime="text/csv"
)