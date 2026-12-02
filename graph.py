import networkx as nx

from provinces import provinces
from roads import roads

graph = nx.Graph()

for province in provinces:
    graph.add_node(province)

for province, connections in roads.items():
     for destination, distance in connections.items():
         graph.add_edge(
            province,
            destination,
            weight=distance,
            )