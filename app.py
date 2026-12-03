import streamlit as st

from provinces import provinces
from map_utils import create_graph_map
from Astar import a_star
from graph import graph

from map_utils_folium import create_map
from streamlit_folium import st_folium


# ==================================================
# PAGE TITLE
# ==================================================

st.title("Dominican Route AI")

st.write("Smart Route Planning System using A* Search")

st.subheader("Route Planner")


# ==================================================
# PROVINCE SELECTION
# ==================================================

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


# ==================================================
# SESSION STATE
# ==================================================

if "path" not in st.session_state:
        st.session_state.path = None

if "distance" not in st.session_state:
        st.session_state.distance = None

if "explored_nodes" not in st.session_state:
        st.session_state.explored_nodes = None


# ==================================================
# ROAD CLOSURES
# ==================================================

st.subheader("Road Closures")

road_options = []

for province in graph.nodes():

        for neighbor in graph.neighbors(province):

                road_name = graph[province][neighbor]["road_name"]

                option = (
                        province,
                        neighbor,
                        road_name
                )

                reverse_option = (
                        neighbor,
                        province,
                        road_name
                )

                # Avoid showing the same road twice
                if reverse_option not in road_options:
                        road_options.append(option)


selected_closed_roads = st.multiselect(
        "Select roads to close",
        road_options,
        format_func=lambda road:
        f"{road[0]} → {road[1]} | {road[2]}"
)


# ==================================================
# FIND BEST ROUTE
# ==================================================

if st.button("Find Best Route"):

        closed_roads = [
                (road[0], road[1])
                for road in selected_closed_roads
        ]

        path, distance, explored_nodes = a_star(
                start_province,
                destination_province,
                closed_roads
        )

        st.session_state.path = path
        st.session_state.distance = distance
        st.session_state.explored_nodes = explored_nodes


# ==================================================
# ROUTE RESULTS
# ==================================================

if st.session_state.path:

        st.success("Best Route Found!")

        st.write("Route:")

        st.write(
                " -> ".join(st.session_state.path)
        )

        st.write(
                f"Total distance: "
                f"{st.session_state.distance} km"
        )

        if st.session_state.explored_nodes is not None:

                st.write(
                        f"Provinces explored by A*: "
                        f"{len(st.session_state.explored_nodes)}"
                )


# ==================================================
# GRAPH VIEW
# ==================================================

graph_map = create_graph_map(
        st.session_state.path,
        start_province,
        destination_province,
        st.session_state.explored_nodes
)

st.pyplot(graph_map)


# ==================================================
# REAL MAP VIEW
# ==================================================

st.subheader("Real Map View")

real_map = create_map(
        st.session_state.path
)

st_folium(
        real_map,
        width=1000,
        height=500
)