import streamlit as st

from provinces import provinces
from map_utils import create_graph_map
from Astar import a_star

from map_utils_folium import create_map
from streamlit_folium import st_folium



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

        st.session_state.path = path
        st.session_state.distance = distance

if st.session_state.path:
        st.success("Best Route Found!")

        st.write("Route:")
        st.write(" -> ".join(st.session_state.path))

        st.write(
                f"Total distance: {st.session_state.distance} km"
        )
graph_map = create_graph_map(
        st.session_state.path,
        start_province,
        destination_province
)

st.pyplot(graph_map)

st.subheader("Real Map View")

real_map = create_map(
        st.session_state.path
)

st_folium(
        real_map,
        width=1000,
        height=500,
)