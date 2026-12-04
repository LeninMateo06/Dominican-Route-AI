import json
import matplotlib.pyplot as plt
import networkx as nx

from matplotlib.patches import Polygon
from matplotlib.lines import Line2D

from provinces import provinces
from graph import graph


def create_graph_map(
        path=None,
        start=None,
        destination=None,
        explored_nodes=None,
        show_network=False,
        closed_roads=None,
        traffic_roads=None
):

    fig, ax = plt.subplots(figsize=(12, 7))

    closed_roads = closed_roads or []
    traffic_roads = traffic_roads or {}
    explored_nodes = explored_nodes or []

    # ==================================================
    # LOAD DOMINICAN REPUBLIC MAP
    # ==================================================

    with open(
            "dominican_republic.geojson",
            "r",
            encoding="utf-8"
    ) as file:
        country_data = json.load(file)

    geometry = country_data["features"][0]["geometry"]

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

    # ==================================================
    # GRAPH POSITIONS
    # ==================================================

    positions = {}

    for province, coordinates in provinces.items():

        latitude, longitude = coordinates

        positions[province] = (
            longitude,
            latitude
        )

    # ==================================================
    # ROAD CONDITIONS
    # ==================================================

    normal_edges = []
    closed_edges = []
    medium_traffic_edges = []
    heavy_traffic_edges = []

    for province1, province2 in graph.edges():

        road = (province1, province2)
        reverse_road = (province2, province1)

        # Closed roads have priority over traffic
        if road in closed_roads or reverse_road in closed_roads:

            closed_edges.append(road)

        else:

            multiplier = traffic_roads.get(
                road,
                traffic_roads.get(reverse_road, 1.0)
            )

            if multiplier >= 1.7:

                heavy_traffic_edges.append(road)

            elif multiplier > 1.0:

                medium_traffic_edges.append(road)

            else:

                normal_edges.append(road)

    # ==================================================
    # NETWORK VISIBILITY
    # ==================================================

    if show_network:

        visible_nodes = list(graph.nodes())

        # Draw normal roads
        nx.draw_networkx_edges(
            graph,
            positions,
            edgelist=normal_edges,
            ax=ax,
            width=2,
            alpha=0.35,
            edge_color="#7dd3fc"
        )

        # Draw medium traffic roads
        nx.draw_networkx_edges(
            graph,
            positions,
            edgelist=medium_traffic_edges,
            ax=ax,
            width=4,
            edge_color="#facc15"
        )

        # Draw heavy traffic roads
        nx.draw_networkx_edges(
            graph,
            positions,
            edgelist=heavy_traffic_edges,
            ax=ax,
            width=4,
            edge_color="#f97316"
        )

        # Draw closed roads
        nx.draw_networkx_edges(
            graph,
            positions,
            edgelist=closed_edges,
            ax=ax,
            width=4,
            edge_color="#ef4444",
            style="dashed"
        )

    else:

        visible_nodes = list(path or [])

        if start and start not in visible_nodes:
            visible_nodes.append(start)

        if destination and destination not in visible_nodes:
            visible_nodes.append(destination)

        explored_nodes = []

    # ==================================================
    # BEST ROUTE
    # ==================================================

    if path:

        for i in range(len(path) - 1):

            province1 = path[i]
            province2 = path[i + 1]

            road = (province1, province2)
            reverse_road = (province2, province1)

            multiplier = traffic_roads.get(
                road,
                traffic_roads.get(reverse_road, 1.0)
            )

            # Draw traffic outline around the best route
            if show_network and multiplier > 1.0:

                if multiplier >= 1.7:
                    traffic_color = "#f97316"

                else:
                    traffic_color = "#facc15"

                nx.draw_networkx_edges(
                    graph,
                    positions,
                    edgelist=[road],
                    ax=ax,
                    width=8,
                    edge_color=traffic_color
                )

            # Draw best route in blue
            nx.draw_networkx_edges(
                graph,
                positions,
                edgelist=[road],
                ax=ax,
                width=4,
                edge_color="#38bdf8"
            )

    # ==================================================
    # PROVINCE NODES
    # ==================================================

    normal_nodes = [
        node
        for node in visible_nodes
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
    if normal_nodes:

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

    # ==================================================
    # PROVINCE LABELS
    # ==================================================

    label_positions = {}

    for province, (x, y) in positions.items():

        label_positions[province] = (
            x,
            y + 0.055
        )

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

    # Draw visible province labels
    labels = nx.draw_networkx_labels(
        graph,
        label_positions,
        labels={
            node: node
            for node in visible_nodes
        },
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

    # ==================================================
    # MAP STYLE
    # ==================================================

    ax.set_xlim(-72.1, -68.2)
    ax.set_ylim(17.4, 20.1)

    fig.patch.set_facecolor("#0e1117")
    ax.set_facecolor("#0e1117")

    ax.set_title(
        "Dominican Republic Route Network",
        color="white",
        fontsize=18
    )

    # ==================================================
    # DYNAMIC LEGEND
    # ==================================================

    legend_elements = [

        Line2D(
            [0],
            [0],
            marker="o",
            color="none",
            markerfacecolor="#22c55e",
            markeredgecolor="white",
            markersize=10,
            label="Start"
        ),

        Line2D(
            [0],
            [0],
            marker="o",
            color="none",
            markerfacecolor="#ef4444",
            markeredgecolor="white",
            markersize=10,
            label="Destination"
        ),

        Line2D(
            [0],
            [0],
            color="#38bdf8",
            linewidth=4,
            label="Best Route"
        )
    ]

    if show_network:

        legend_elements.extend([

            Line2D(
                [0],
                [0],
                marker="o",
                color="none",
                markerfacecolor="#facc15",
                markeredgecolor="white",
                markersize=8,
                label="Explored by A*"
            ),

            Line2D(
                [0],
                [0],
                color="#7dd3fc",
                linewidth=2,
                label="Normal Road"
            ),

            Line2D(
                [0],
                [0],
                color="#facc15",
                linewidth=4,
                label="Medium Traffic"
            ),

            Line2D(
                [0],
                [0],
                color="#f97316",
                linewidth=4,
                label="Heavy Traffic"
            ),

            Line2D(
                [0],
                [0],
                color="#ef4444",
                linewidth=4,
                linestyle="--",
                label="Road Closed"
            )
        ])

    legend = fig.legend(
        handles=legend_elements,
        loc="lower right",
        bbox_to_anchor=(0.95, 0.08),
        fontsize=9,
        frameon=True
    )

    legend.get_frame().set_facecolor("#0e1117")
    legend.get_frame().set_edgecolor("white")
    legend.get_frame().set_alpha(0.95)

    for text in legend.get_texts():
        text.set_color("white")

    ax.axis("off")

    return fig