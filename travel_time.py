from graph import graph


# Estimated average speed in km/h
ROAD_SPEEDS = {
    "highway": 90,
    "primary": 60,
    "secondary": 45,
    "urban": 30,
    "mountain": 35
}


def calculate_travel_time(path, traffic_roads=None):

    if traffic_roads is None:
        traffic_roads = {}

    if not path:
        return 0

    total_time = 0

    for i in range(len(path) - 1):

        province1 = path[i]
        province2 = path[i + 1]

        road_data = graph[province1][province2]

        distance = road_data["distance"]
        road_type = road_data["road_type"]

        speed = ROAD_SPEEDS.get(road_type, 60)

        # Calculate travel time in hours
        segment_time = distance / speed

        # Check traffic in both directions
        road = (province1, province2)
        reverse_road = (province2, province1)

        if road in traffic_roads:

            segment_time *= traffic_roads[road]

        elif reverse_road in traffic_roads:

            segment_time *= traffic_roads[reverse_road]

        total_time += segment_time

    # Convert hours to minutes
    return round(total_time * 60)


def format_travel_time(total_minutes):

    hours = total_minutes // 60
    minutes = total_minutes % 60

    if hours == 0:
        return f"{minutes} min"

    return f"{hours}h {minutes}m"