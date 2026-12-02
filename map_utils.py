import folium

from provinces import provinces
from roads import roads



def create_map(path=None):
    dominican_map = folium.Map(
        location=[18.7357, -70.1627],
        zoom_start=8
    )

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
