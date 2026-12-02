import streamlit as st
from provinces import provinces
from streamlit_folium import st_folium
from map_utils import create_map



st.title("Dominican Route AI")

st.write("Smart Route Planning System using A* Search")

st.subheader("Route Planner")

provinces_names = list(provinces.keys())

start_province = st.selectbox(
        "Starting Province",
        provinces_names

)

destination_province = st.selectbox(
        "Destination Province",
        provinces_names,
        index=1

)

if st.button("Find Best Route"):
    st.write("Route calculation will be added next.")



dominican_map = create_map()

st_folium(
        dominican_map,
        width=1000,
        height=600
)