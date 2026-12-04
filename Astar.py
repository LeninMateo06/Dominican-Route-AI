import math

from provinces import provinces
from graph import graph


def heuristic(province, destination):
    lat1, lon1 = provinces[province]
    lat2, lon2 = provinces[destination]

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    latitude_difference = lat2 - lat1
    longitude_difference = lon2 - lon1

    a = (
        math.sin(latitude_difference / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(longitude_difference / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    earth_radius = 6371

    return earth_radius * c


def a_star(
        start,
        destination,
        closed_roads=None,
        traffic_roads=None
 ):

    if closed_roads is None:
        closed_roads = []

    if traffic_roads is None:
        traffic_roads = {}

    open_set = [start]

    came_from = {}

    g_score = {
        province: float("inf")
        for province in provinces
    }

    g_score[start] = 0

    f_score = {
        province: float("inf")
        for province in provinces
    }

    f_score[start] = heuristic(
        start,
        destination
    )

    # Keep track of explored provinces
    explored_nodes = []

    while open_set:

        current = min(
            open_set,
            key=lambda province: f_score[province]
        )

        # Add current node to explored list
        if current not in explored_nodes:
            explored_nodes.append(current)

        # Destination found
        if current == destination:

            path = [current]

            while current in came_from:
                current = came_from[current]
                path.append(current)

            path.reverse()

            route_distance = 0

            for i in range(len(path) - 1):
                province1 = path[i]
                province2 = path[i + 1]

                route_distance += graph[
                    province1
                ][province2]["distance"]

            route_cost = g_score[destination]

            return (
                path,
                route_distance,
                route_cost,
                explored_nodes
            )



        open_set.remove(current)

        for neighbor in graph.neighbors(current):

            road = (current, neighbor)
            reverse_road = (neighbor, current)

            if road in closed_roads or reverse_road in closed_roads:
                continue

            distance = graph[current][neighbor]["weight"]

            traffic_multiplier = 1.0

            if road in traffic_roads:
                traffic_multiplier = traffic_roads[road]

            elif reverse_road in traffic_roads:
                traffic_multiplier = traffic_roads[reverse_road]

            distance = distance * traffic_multiplier

            tentative_g_score = (
                g_score[current]
                + distance
            )

            if tentative_g_score < g_score[neighbor]:

                came_from[neighbor] = current

                g_score[neighbor] = tentative_g_score

                f_score[neighbor] = (
                    tentative_g_score
                    + heuristic(
                        neighbor,
                        destination
                    )
                )

                if neighbor not in open_set:
                    open_set.append(neighbor)

    return None, None, None, explored_nodes