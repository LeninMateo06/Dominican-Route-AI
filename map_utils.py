import folium

from provinces import provinces
from roads import roads



def create_map():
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

            folium.PolyLine(
                locations=[
                    start_coordinates,
                    end_coordinates
                ],
                tooltip=f"{province} to {destination}: {distance} km"
            ).add_to(dominican_map)

    return dominican_map
