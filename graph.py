import networkx as nx

from provinces import provinces
from roads import roads, road_info


graph = nx.Graph()


# Add all provinces as nodes
for province in provinces:
    graph.add_node(province)


# Add all roads as edges
for province, connections in roads.items():
    for destination, distance in connections.items():

        info = road_info[(province, destination)]

        graph.add_edge(
            province,
            destination,
            weight=distance,
            distance=distance,
            road_name=info["name"],
            road_type=info["type"]
        )