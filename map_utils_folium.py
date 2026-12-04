import folium

from provinces import provinces
from roads import roads


def create_map(
        path=None,
        start=None,
        destination=None,
        explored_nodes=None,
        show_network=False,
        closed_roads=None,
        traffic_roads=None
):

    explored_nodes = explored_nodes or []
    closed_roads = closed_roads or []
    traffic_roads = traffic_roads or {}

    # ==================================================
    # CREATE REAL MAP
    # ==================================================

    dominican_map = folium.Map(
        location=[18.75, -70.15],
        zoom_start=8,
        min_zoom=8,
        max_bounds=True,
        tiles="OpenStreetMap"
    )

    dominican_map.fit_bounds([
        [17.45, -71.85],
        [20.00, -68.25]
    ])

    dominican_map.options["maxBounds"] = [
        [17.45, -71.85],
        [20.00, -68.25]
    ]

    # ==================================================
    # NETWORK VISIBILITY
    # ==================================================

    if show_network:

        visible_nodes = list(provinces.keys())

    else:

        visible_nodes = list(path or [])

        if start and start not in visible_nodes:
            visible_nodes.append(start)

        if destination and destination not in visible_nodes:
            visible_nodes.append(destination)

        explored_nodes = []

    # ==================================================
    # PROVINCE MARKERS
    # ==================================================

    for province, coordinates in provinces.items():

        if province not in visible_nodes:
            continue

        if province == start:
            marker_color = "green"

        elif province == destination:
            marker_color = "red"

        elif province in explored_nodes:
            marker_color = "orange"

        else:
            marker_color = "blue"

        folium.Marker(
            location=coordinates,
            popup=province,
            tooltip=province,
            icon=folium.Icon(
                color=marker_color,
                icon="info-sign"
            )
        ).add_to(dominican_map)

    # ==================================================
    # ROAD CONNECTIONS
    # ==================================================

    drawn_roads = set()

    for province, connections in roads.items():

        for destination_province, distance in connections.items():

            road_key = tuple(
                sorted([
                    province,
                    destination_province
                ])
            )

            if road_key in drawn_roads:
                continue

            drawn_roads.add(road_key)

            start_coordinates = provinces[province]

            end_coordinates = provinces[
                destination_province
            ]

            road = (
                province,
                destination_province
            )

            reverse_road = (
                destination_province,
                province
            )

            # ==================================================
            # CHECK ROAD CONDITIONS
            # ==================================================

            is_closed = (
                road in closed_roads
                or reverse_road in closed_roads
            )

            multiplier = traffic_roads.get(
                road,
                traffic_roads.get(reverse_road, 1.0)
            )

            if is_closed:

                road_status = "Road Closed"
                road_color = "#ef4444"

            elif multiplier >= 1.7:

                road_status = "Heavy Traffic"
                road_color = "#f97316"

            elif multiplier > 1.0:

                road_status = "Medium Traffic"
                road_color = "#facc15"

            else:

                road_status = "Normal Road"
                road_color = "#60a5fa"

            # ==================================================
            # CHECK IF ROAD BELONGS TO BEST ROUTE
            # ==================================================

            is_best_route = False

            if path:

                for i in range(len(path) - 1):

                    if (
                        province == path[i]
                        and destination_province == path[i + 1]
                    ) or (
                        destination_province == path[i]
                        and province == path[i + 1]
                    ):

                        is_best_route = True
                        break

            # Road information displayed on hover
            road_tooltip = (
                f"{province} → {destination_province}"
                f"<br>Estimated Distance: {distance} km"
                f"<br>Status: {road_status}"
            )

            # ==================================================
            # DRAW BEST ROUTE
            # ==================================================

            if is_best_route:

                # Draw traffic outline around the best route
                if show_network and multiplier > 1.0 and not is_closed:

                    folium.PolyLine(
                        locations=[
                            start_coordinates,
                            end_coordinates
                        ],
                        color=road_color,
                        weight=10,
                        opacity=1,
                        tooltip=road_tooltip
                    ).add_to(dominican_map)

                # Draw best route in blue
                folium.PolyLine(
                    locations=[
                        start_coordinates,
                        end_coordinates
                    ],
                    color="#38bdf8",
                    weight=6,
                    opacity=1,
                    tooltip=(
                        road_tooltip
                        + "<br>Best Route"
                    )
                ).add_to(dominican_map)

            # ==================================================
            # DRAW OTHER ROADS
            # ==================================================

            elif show_network:

                # Closed roads
                if is_closed:

                    folium.PolyLine(
                        locations=[
                            start_coordinates,
                            end_coordinates
                        ],
                        color="#ef4444",
                        weight=5,
                        opacity=1,
                        dash_array="8, 8",
                        tooltip=road_tooltip
                    ).add_to(dominican_map)

                # Roads with traffic
                elif multiplier > 1.0:

                    folium.PolyLine(
                        locations=[
                            start_coordinates,
                            end_coordinates
                        ],
                        color=road_color,
                        weight=5,
                        opacity=1,
                        tooltip=road_tooltip
                    ).add_to(dominican_map)

                # Normal roads
                else:

                    folium.PolyLine(
                        locations=[
                            start_coordinates,
                            end_coordinates
                        ],
                        color="#60a5fa",
                        weight=2,
                        opacity=0.45,
                        tooltip=road_tooltip
                    ).add_to(dominican_map)

    # ==================================================
    # DYNAMIC LEGEND
    # ==================================================

    legend_html = """
    <div style="
        position: fixed;
        bottom: 20px;
        left: 20px;
        width: 135px;
        background-color: rgba(255, 255, 255, 0.92);
        border: 1.5px solid #666;
        z-index: 9999;
        font-size: 11px;
        padding: 7px 9px;
        border-radius: 6px;
        line-height: 1.4;
        color: #111;
        box-shadow: 2px 2px 6px rgba(0,0,0,0.25);
    ">

        <b style="font-size: 12px; color: #111;">
            Map Legend
        </b><br>

        <span style="color: green; font-weight: bold;">●</span>
        Start<br>

        <span style="color: red; font-weight: bold;">●</span>
        Destination<br>

        <span style="color: #38bdf8; font-weight: bold;">━━</span>
        Best Route<br>
    """

    # Additional information for A* Search View
    if show_network:

        legend_html += """

        <span style="color: orange; font-weight: bold;">●</span>
        Explored by A*<br>

        <span style="color: blue; font-weight: bold;">●</span>
        Other Provinces<br>

        <span style="color: #60a5fa; font-weight: bold;">━━</span>
        Normal Road<br>

        <span style="color: #facc15; font-weight: bold;">━━</span>
        Medium Traffic<br>

        <span style="color: #f97316; font-weight: bold;">━━</span>
        Heavy Traffic<br>

        <span style="color: #ef4444; font-weight: bold;">┅┅</span>
        Road Closed<br>
        """

    legend_html += """
    </div>
    """

    dominican_map.get_root().html.add_child(
        folium.Element(legend_html)
    )

    return dominican_map