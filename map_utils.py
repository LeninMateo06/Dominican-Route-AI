import json
import matplotlib.pyplot as plt
import networkx as nx

from matplotlib.patches import Polygon
from provinces import provinces
from graph import graph



def create_graph_map(
        path=None,
        start=None,
        destination=None,
        explored_nodes=None
    ):
    fig, ax = plt.subplots(figsize=(12, 7))

    # Load Dominican Republic GeoJSON
    with open("dominican_republic.geojson", "r", encoding="utf-8") as file:
        country_data = json.load(file)

    geometry = country_data["features"][0]["geometry"]

    # Support both Polygon and MultiPolygon
    if geometry["type"] == "Polygon":
        polygons = [geometry["coordinates"]]

    elif geometry["type"] == "MultiPolygon":
        polygons = geometry["coordinates"]

    else:
        polygons = []

    # Draw Dominican Republic silhouette
    for polygon_coordinates in polygons:
        coordinates = polygon_coordinates[0]

        polygon = Polygon(
            coordinates,
            closed=True,
            facecolor="#2f855a",
            edgecolor="#d9f0ff",
            linewidth=2,
            alpha=0.95
        )

        ax.add_patch(polygon)

    # Create graph positions using latitude and longitude
    positions = {}

    for province, coordinates in provinces.items():
        latitude, longitude = coordinates
        positions[province] = (longitude, latitude)

    # Draw normal road connections
    nx.draw_networkx_edges(
        graph,
        positions,
        ax=ax,
        width=2,
        alpha=0.35,
        edge_color="#7dd3fc"
    )

    # Normal nodes (all except start and destination)
    explored_nodes = explored_nodes or []

    normal_nodes = [
        node
        for node in graph.nodes()
        if node != start
           and node != destination
           and node not in explored_nodes
    ]

    explored_only = [
        node
        for node in explored_nodes
        if node != start
           and node != destination
    ]


    # Draw normal province nodes

    nx.draw_networkx_nodes(
        graph,
        positions,
        nodelist=normal_nodes,
        ax=ax,
        node_size=170,
        node_color="#e2e8f0",
        edgecolors="#0ea5e9",
        linewidths=2
    )

    # Draw explored nodes
    if explored_only:
        nx.draw_networkx_nodes(
            graph,
            positions,
            nodelist=explored_only,
            ax=ax,
            node_size=220,
            node_color="#facc15",
            edgecolors="white",
            linewidths=2
        )

    # Draw start node
    if start:
        nx.draw_networkx_nodes(
            graph,
            positions,
            nodelist=[start],
            ax=ax,
            node_size=450,
            node_color="#22c55e",
            edgecolors="white",
            linewidths=3
        )

    # Draw destination node
    if destination:
        nx.draw_networkx_nodes(
            graph,
            positions,
            nodelist=[destination],
            ax=ax,
            node_size=450,
            node_color="#ef4444",
            edgecolors="white",
            linewidths=3
        )

    label_positions = {}

    for province, (x, y) in positions.items():
        label_positions[province] = (x, y + 0.055)

    # Manual label adjustments
    label_positions["Santo Domingo"] = (
        positions["Santo Domingo"][0] + 0.10,
        positions["Santo Domingo"][1] + 0.08
    )

    label_positions["Distrito Nacional"] = (
        positions["Distrito Nacional"][0] - 0.03,
        positions["Distrito Nacional"][1] + 0.18
    )

    label_positions["Espaillat"] = (
        positions["Espaillat"][0] - 0.08,
        positions["Espaillat"][1] - 0.02
    )

    label_positions["Hermanas Mirabal"] = (
        positions["Hermanas Mirabal"][0] + 0.10,
        positions["Hermanas Mirabal"][1] + 0.08
    )
    labels = nx.draw_networkx_labels(
        graph,
        label_positions,
        ax=ax,
        font_size=6.5,
        font_color="white"
    )

    for label in labels.values():
        label.set_bbox(
            dict(
                facecolor="#0e1117",
                edgecolor="none",
                alpha=0.65,
                pad=1.5
            )
        )

    # Highlight route found by A*
    if path:
        route_edges = []

        for i in range(len(path) - 1):
            route_edges.append((path[i], path[i + 1]))

        nx.draw_networkx_edges(
            graph,
            positions,
            edgelist=route_edges,
            ax=ax,
            width=4,
            edge_color="#38bdf8"
        )

    # Focus on Dominican Republic
    ax.set_xlim(-72.1, -68.2)
    ax.set_ylim(17.4, 20.1)

    # Dark style
    fig.patch.set_facecolor("#0e1117")
    ax.set_facecolor("#0e1117")



    ax.set_title(
        "Dominican Republic Route Network",
        color="white",
        fontsize=18
    )

    ax.axis("off")


    return fig