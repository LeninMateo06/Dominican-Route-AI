import math

from provinces import provinces
from graph import graph


# ==========================================================
# HEURISTIC FUNCTION - HAVERSINE FORMULA
# Calculates the estimated geographical distance between
# the current province and the destination.
# This represents h(n) in the A* algorithm.
# ==========================================================

def heuristic(province, destination):

    # Get the latitude and longitude of both provinces
    lat1, lon1 = provinces[province]
    lat2, lon2 = provinces[destination]

    # Convert geographical coordinates from degrees to radians
    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    latitude_difference = lat2 - lat1
    longitude_difference = lon2 - lon1

    # Haversine formula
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

    # Average radius of the Earth in kilometers
    earth_radius = 6371

    return earth_radius * c


# ==========================================================
# A* SEARCH ALGORITHM
# Finds the lowest-cost available route between provinces.
#
# f(n) = g(n) + h(n)
#
# g(n): Accumulated cost from the starting province.
# h(n): Estimated distance to the destination.
# f(n): Estimated total cost of the route.
# ==========================================================

def a_star(
        start,
        destination,
        closed_roads=None,
        traffic_roads=None
):

    # Initialize road conditions if none were provided
    if closed_roads is None:
        closed_roads = []

    if traffic_roads is None:
        traffic_roads = {}


    # ======================================================
    # INITIALIZATION
    # Prepare the frontier, path history, and initial scores.
    # ======================================================

    # Frontier: provinces available to be explored
    open_set = [start]

    # Stores the previous province of each node
    came_from = {}

    # Initialize the accumulated cost of every province
    # to infinity because they have not been reached yet
    g_score = {
        province: float("inf")
        for province in provinces
    }

    # The cost of reaching the starting province is zero
    g_score[start] = 0

    # Initialize the estimated total cost of every province
    f_score = {
        province: float("inf")
        for province in provinces
    }

    # Since g(n) is zero at the start, f(n) equals h(n)
    f_score[start] = heuristic(
        start,
        destination
    )

    # Keep track of explored provinces for visualization
    explored_nodes = []


    # ======================================================
    # MAIN SEARCH LOOP
    # Continue searching while there are available nodes
    # in the frontier.
    # ======================================================

    while open_set:

        # Select the province with the lowest f(n) value
        current = min(
            open_set,
            key=lambda province: f_score[province]
        )

        # Add the current province to the explored list
        if current not in explored_nodes:
            explored_nodes.append(current)


        # ==================================================
        # GOAL TEST AND PATH RECONSTRUCTION
        # If the destination is reached, reconstruct the
        # best route using the previous nodes.
        # ==================================================

        if current == destination:

            path = [current]

            # Follow previous nodes back to the starting point
            while current in came_from:
                current = came_from[current]
                path.append(current)

            # Reverse the path to obtain the correct order
            # from the starting province to the destination
            path.reverse()


            # ==============================================
            # ROUTE DISTANCE AND ROUTE COST
            # Distance represents the estimated kilometers.
            # Cost includes the simulated traffic penalties.
            # ==============================================

            route_distance = 0

            for i in range(len(path) - 1):
                province1 = path[i]
                province2 = path[i + 1]

                # Add the original distance of each road
                route_distance += graph[
                    province1
                ][province2]["distance"]

            # Total accumulated cost, including traffic
            route_cost = g_score[destination]

            return (
                path,
                route_distance,
                route_cost,
                explored_nodes
            )


        # ==================================================
        # EXPLORE NEIGHBORING PROVINCES
        # Remove the current province from the frontier and
        # evaluate its connected provinces.
        # ==================================================

        open_set.remove(current)

        for neighbor in graph.neighbors(current):

            # Check both directions because the graph
            # is undirected
            road = (current, neighbor)
            reverse_road = (neighbor, current)


            # ==============================================
            # ROAD CLOSURE SIMULATION
            # Skip closed roads so the algorithm can search
            # for alternative routes.
            # ==============================================

            if road in closed_roads or reverse_road in closed_roads:
                continue


            # ==============================================
            # TRAFFIC SIMULATION
            # Modify the cost of a road based on its traffic.
            #
            # Normal Traffic: 1.0
            # Medium Traffic: 1.3
            # Heavy Traffic:  1.7
            #
            # Traffic affects g(n), not h(n).
            # ==============================================

            distance = graph[current][neighbor]["weight"]

            traffic_multiplier = 1.0

            if road in traffic_roads:
                traffic_multiplier = traffic_roads[road]

            elif reverse_road in traffic_roads:
                traffic_multiplier = traffic_roads[reverse_road]

            # Apply the traffic penalty to the road cost
            distance = distance * traffic_multiplier

            # Calculate the possible new accumulated cost
            tentative_g_score = (
                g_score[current]
                + distance
            )


            # ==============================================
            # UPDATE NODE SCORES
            # If the new path has a lower cost, update the
            # previous node, g(n), and f(n).
            # ==============================================

            if tentative_g_score < g_score[neighbor]:

                # Store the previous province
                came_from[neighbor] = current

                # Update g(n) with the lower accumulated cost
                g_score[neighbor] = tentative_g_score

                # Apply the A* evaluation formula:
                # f(n) = g(n) + h(n)
                f_score[neighbor] = (
                    tentative_g_score
                    + heuristic(
                        neighbor,
                        destination
                    )
                )

                # Add the neighboring province to the frontier
                # if it is not already there
                if neighbor not in open_set:
                    open_set.append(neighbor)


    # ======================================================
    # NO AVAILABLE ROUTE
    # If the frontier becomes empty without reaching the
    # destination, there is no available route.
    # ======================================================

    return None, None, None, explored_nodes