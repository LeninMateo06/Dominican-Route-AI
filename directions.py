from graph import graph
from travel_time import calculate_travel_time, format_travel_time


def generate_directions(path, traffic_roads=None):

    if traffic_roads is None:
        traffic_roads = {}

    if not path:
        return []

    directions = []

    for i in range(len(path) - 1):

        province1 = path[i]
        province2 = path[i + 1]

        road_data = graph[province1][province2]

        road = (province1, province2)
        reverse_road = (province2, province1)

        multiplier = traffic_roads.get(
            road,
            traffic_roads.get(reverse_road, 1.0)
        )

        # Determine traffic conditions
        if multiplier >= 1.7:
            traffic_status = "Heavy Traffic"

        elif multiplier > 1.0:
            traffic_status = "Medium Traffic"

        else:
            traffic_status = "No Traffic"

        # Calculate estimated time for this segment
        segment_time = calculate_travel_time(
            [province1, province2],
            traffic_roads
        )

        # Save driving instruction
        directions.append({
            "step": i + 1,
            "start": province1,
            "destination": province2,
            "road_name": road_data["road_name"],
            "road_type": road_data["road_type"],
            "distance": road_data["distance"],
            "travel_time": format_travel_time(segment_time),
            "traffic": traffic_status
        })

    return directions