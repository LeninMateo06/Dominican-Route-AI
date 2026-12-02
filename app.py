import streamlit as st
from provinces import provinces
from streamlit_folium import st_folium
from map_utils import create_map
from Astar import a_star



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

if "path" not in st.session_state:
        st.session_state.path = None

if "distance" not in st.session_state:
        st.session_state.distance = None

if st.button("Find Best Route"):
        path, distance = a_star(
                start_province,
                destination_province
        )

        if path:
           st.success("Best Route Found!")

           st.write("Route: ")
           st.write(" -> ".join(path))

           st.write(f"Total distance: {distance} km")

        else:
           st.error("No route found")


dominican_map = create_map(st.session_state.path)

st_folium(
        dominican_map,
        width=1000,
        height=600
)