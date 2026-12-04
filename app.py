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

if "route_cost" not in st.session_state:
        st.session_state.route_cost = None

if "searched" not in st.session_state:
        st.session_state.searched = False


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
# TRAFFIC
# ==================================================

st.subheader("Traffic")

traffic_road = st.selectbox(
        "Select road with traffic",
        [None] + road_options,
        format_func=lambda road:
        "No traffic"
        if road is None
        else f"{road[0]} → {road[1]} | {road[2]}"
)

traffic_level = st.selectbox(
        "Traffic level",
        [
                "None",
                "Medium",
                "Heavy"
        ]
)

traffic_roads = {}

if traffic_road is not None:

        if traffic_level == "Medium":
                multiplier = 1.3

        elif traffic_level == "Heavy":
                multiplier = 1.7

        else:
                multiplier = 1.0

        if multiplier > 1.0:
                traffic_roads[
                        (
                                traffic_road[0],
                                traffic_road[1]
                        )
                ] = multiplier


# ==================================================
# FIND BEST ROUTE
# ==================================================

if st.button("Find Best Route"):

        st.session_state.searched = True

        closed_roads = [
                (road[0], road[1])
                for road in selected_closed_roads
        ]

        path, distance, route_cost, explored_nodes = a_star(
                start_province,
                destination_province,
                closed_roads,
                traffic_roads
        )

        st.session_state.path = path
        st.session_state.distance = distance
        st.session_state.route_cost = route_cost
        st.session_state.explored_nodes = explored_nodes


# ==================================================
# ROUTE RESULTS
# ==================================================

if st.session_state.searched:

        if st.session_state.path:

                st.success("Best Route Found!")

                st.write("Route:")

                st.write(
                        " -> ".join(st.session_state.path)
                )
                col1, col2, col3 = st.columns(3)

                with col1:
                        st.metric(
                                "Estimated Distance",
                                f"{st.session_state.distance} km"
                        )

                with col2:
                        st.metric(
                                "Route Cost",
                                f"{st.session_state.route_cost:.1f}"
                        )

                with col3:
                        st.metric(
                                "A* Nodes Explored",
                                len(st.session_state.explored_nodes)
                        )

                with st.expander("Route Details"):

                        for i in range(len(st.session_state.path) - 1):
                                province1 = st.session_state.path[i]
                                province2 = st.session_state.path[i + 1]

                                road_data = graph[province1][province2]

                                st.write(
                                        f"**{province1} → {province2}**"
                                )

                                st.write(
                                        f"Road: {road_data['road_name']}"
                                )

                                st.write(
                                        f"Type: {road_data['road_type'].title()}"
                                )

                                st.write(
                                        f"Estimated segment distance: "
                                        f"{road_data['distance']} km"
                                )

                                st.divider()



        else:

                st.error(
                        "No route available. "
                        "Please change the road closures and try again."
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