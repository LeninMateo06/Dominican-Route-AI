# 🇩🇴 Dominican GPS

### Getting there shouldn't be complicated. Your destination is just two steps away.

**Smart Route Planning System Powered by A* Search Algorithm**

## Live Application

Access Dominican GPS here:

https://dominican-route-ai.streamlit.app/

## Project Overview

Dominican GPS is an intelligent route planning application developed in Python that uses the A* Search Algorithm to find the best available route between provinces in the Dominican Republic.

The application allows users to simulate traffic conditions and road closures, calculate estimated travel distances and travel times, and visualize how the algorithm explores different provinces before selecting a route.

This project was developed as part of the Artificial Intelligence course at Oklahoma Christian University.

## Motivation

As someone from the Dominican Republic, I wanted to apply the concepts learned in my Artificial Intelligence class to a project related to my home country.

After learning about informed search algorithms and their applications in GPS navigation, I decided to develop my own route planning system using Dominican provinces and road connections.

My goal was to create an interactive application that not only finds a route but also allows users to understand how A* makes decisions under different road conditions.

## Main Features

- Custom A* Search Algorithm implementation.
- Route planning across all 31 provinces and the National District.
- Medium and heavy traffic simulation.
- Multiple road closures.
- Alternative route calculation.
- Estimated travel distance.
- Estimated travel time.
- Route cost calculation.
- Number of nodes explored by A*.
- Step-by-step driving instructions between provinces.
- Interactive map using OpenStreetMap.
- Graph visualization using NetworkX and Matplotlib.
- Navigation View and A* Search Network View.
- Visual traffic and road closure indicators.
- Reset Route functionality.
- Custom navy blue user interface.

## How A* Search Works

The A* Search Algorithm combines the accumulated path cost with a heuristic to determine which node should be explored next.

**f(n) = g(n) + h(n)**

- **g(n):** Accumulated cost from the starting province to the current province.
- **h(n):** Estimated geographical distance from the current province to the destination.
- **f(n):** Estimated total route cost used to select the next node.

The algorithm selects the node with the lowest f(n) value from the frontier and continues exploring until it reaches the destination or determines that no route is available.

The heuristic uses the Haversine formula to calculate geographical distances based on latitude and longitude.

## Road Network

The Dominican Republic is represented as an undirected weighted graph.

- Nodes represent provinces and the National District.
- Edges represent road connections.
- Weights represent estimated road distances.
- Road attributes include road names and road types.

Road distances are estimated using geographical distances and adjustment factors based on the type of road.

## Traffic Simulation

Traffic conditions modify the cost of individual road connections.

| Traffic Level | Cost Multiplier |
|---|---:|
| No Traffic | 1.0 |
| Medium Traffic | 1.3 |
| Heavy Traffic | 1.7 |

When a road has traffic, its cost increases. This allows A* to determine whether an alternative route has a lower total cost.

Closed roads are excluded from the search.

Traffic multipliers affect the accumulated path cost, not the heuristic. Therefore, the application uses standard A* Search rather than Weighted A* Search.

## Map Visualization

Dominican GPS provides two map visualizations:

**Graph View**

Displays the Dominican Republic as a graph, including provinces, road connections, explored nodes, and the selected route.

**Real Map View**

Displays the route and road network over an interactive OpenStreetMap map using Folium.

Users can switch between a simplified Navigation View and a complete A* Search Network View.

### Map Indicators

| Indicator | Meaning |
|---|---|
| Green Marker | Starting Province |
| Red Marker | Destination Province |
| Yellow/Orange Marker | Node Explored by A* |
| Cyan Line | Best Route |
| Light Blue Line | Normal Road Connection |
| Yellow Line | Medium Traffic |
| Orange Line | Heavy Traffic |
| Dashed Red Line | Road Closure |

## Estimated Travel Time

Travel time is calculated using estimated road distances, average speeds based on road types, and simulated traffic conditions.

| Road Type | Estimated Average Speed |
|---|---:|
| Highway | 90 km/h |
| Primary | 60 km/h |
| Secondary | 45 km/h |
| Urban | 30 km/h |
| Mountain | 35 km/h |

Travel time is calculated after A* selects the route. The algorithm optimizes route cost rather than travel time directly.

## Technologies Used

- **Python:** Main programming language.
- **Streamlit:** Web application and user interface.
- **NetworkX:** Graph representation.
- **Matplotlib:** Graph visualization.
- **Folium:** Interactive geographical map.
- **OpenStreetMap:** Base map.
- **GeoJSON:** Geographical representation of the Dominican Republic.
- **PyCharm:** Development environment.
- **Git and GitHub:** Version control.
- **Streamlit Community Cloud:** Application deployment.

## Project Structure

| File | Description |
|---|---|
| app.py | Main application and user interface |
| Astar.py | Custom A* algorithm and Haversine heuristic |
| provinces.py | Province names and geographical coordinates |
| roads.py | Road connections and estimated distances |
| graph.py | Weighted graph construction |
| map_utils.py | Graph visualization |
| map_utils_folium.py | Interactive geographical map |
| travel_time.py | Estimated travel time calculations |
| directions.py | Driving instruction generation |
| dominican_republic.geojson | Geographical boundaries |
| requirements.txt | Project dependencies |
| .streamlit/config.toml | Application theme configuration |

## Installation and Execution

Clone the repository:

    git clone https://github.com/LeninMateo06/Dominican-Route-AI.git

Navigate to the project directory:

    cd Dominican-Route-AI

Install the required dependencies:

    pip install -r requirements.txt

Run the application:

    python -m streamlit run app.py

## Testing and Results

The following scenarios were tested using Santo Domingo as the starting province and Santiago as the destination.

| Scenario | Estimated Distance | Route Cost | Nodes Explored |
|---|---:|---:|---:|
| Normal Conditions | 200 km | 200.0 | 10 |
| Medium Traffic | 200 km | 224.0 | 12 |
| Heavy Traffic | 245 km | 245.0 | 13 |
| Road Closure | 245 km | 245.0 | 12 |
| Road Closure + Heavy Traffic | 245 km | 262.5 | 15 |

These results demonstrate how A* adapts to different simulated road conditions and selects alternative routes when necessary.

## Connection to Artificial Intelligence

This project applies several concepts covered in the Artificial Intelligence course:

- Search Problems.
- State Space Representation.
- Frontier.
- Path Cost.
- Informed Search.
- Heuristic Functions.
- A* Search.
- Search Performance Evaluation.
- GPS Routing.

The project was inspired by the route planning examples discussed in Professor Griffin's Search lecture.

## Limitations

Dominican GPS is an educational route planning application rather than a commercial GPS navigation system.

- The road network is a simplified representation of the Dominican Republic.
- Road distances and travel times are estimated.
- Traffic conditions and road closures are manually simulated.
- The map connections do not follow exact road geometry.
- Driving instructions represent province-to-province travel rather than exact turn-by-turn navigation.

## Future Improvements

- Integration with real-time traffic data.
- More detailed road networks and connections.
- Accurate road distances and speed information.
- Real-time GPS location.
- Toll cost estimation.
- English and Spanish language support.
- Comparison with other search algorithms, such as Dijkstra's Algorithm and Greedy Best-First Search.



## Developer

**Lenin Mateo**

Computer Science with Cybersecurity

Oklahoma Christian