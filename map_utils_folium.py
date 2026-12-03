import folium

from provinces import provinces
from roads import roads
import xyzservices.providers as xyz


tiles= xyz.OpenStreetMap.HOT
def create_map(path=None):
    dominican_map = folium.Map(
        location=[18.75, -70.15],
        zoom_start=8,
        min_zoom=8,
        max_bounds=True,
        tiles=tiles.build_url(),
        attr=tiles.html_attribution,
        scroll_wheel_zoom=False
    )

    dominican_map.fit_bounds(
        [
            [17.45, -71.85],
            [20.00, -68.25]
        ]
    )


    dominican_map.options["maxBounds"] = [
        [17.45, -71.85],
        [20.00, -68.25]
    ]
    for province, coordinates in provinces.items():
        folium.Marker(
            location=coordinates,
            popup=province,
            tooltip=province
        ).add_to(dominican_map)

    for province, connections in roads.items():
        for destination, distance in connections.items():
            start_coordinates = provinces[province]
            end_coordinates = provinces[destination]

            is_best_route = False

            if path:
                for i in range(len(path) - 1):
                    if (
                        province == path[i]
                        and destination == path[i + 1]
                    ) or (
                        destination == path[i]
                        and province == path[i + 1]
                    ):
                        is_best_route = True

            folium.PolyLine(
                locations=[
                    start_coordinates,
                    end_coordinates
                ],
                weight=6 if is_best_route else 2,
                opacity=1 if is_best_route else 0.5,
                tooltip=f"{province} to {destination}: {distance} km"
            ).add_to(dominican_map)

    return dominican_map
