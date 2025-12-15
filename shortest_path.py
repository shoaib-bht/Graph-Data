import heapq

import utils.transport
import utils.session
GRAPH_DATA = {
    'S': {'A': 7, 'B': 2, 'C': 3},
    'A': {'S': 7, 'B': 3, 'D': 4},
    'B': {'S': 2, 'A': 3, 'D': 4, 'H': 1},
    'C': {'S': 3, 'L': 2},
    'D': {'A': 4, 'B': 4, 'F': 5},
    'F': {'D': 5, 'H': 3},
    'H': {'B': 1, 'F': 3, 'G': 2},
    'G': {'H': 2, 'E': 2},
    'E': {'G': 2, 'K': 5},
    'L': {'C': 2, 'J': 4, 'I': 4},
    'J': {'L': 4, 'I': 6, 'K': 4},
    'I': {'L': 4, 'J': 6, 'K': 4},
    'K': {'J': 4, 'I': 4, 'E': 5}
}

def dijkstra_shortest_path(graph, start_node, end_node):

    distances = {node: float('inf') for node in graph}
    distances[start_node] = 0
    
    predecessors = {node: None for node in graph}
    
    priority_queue = [(0, start_node)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        if current_distance > distances[current_node]:
            continue

        if current_node == end_node:
            break

        for neighbor, weight in graph.get(current_node, {}).items():
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance 
                predecessors[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))

    path = []
    current = end_node
    while current is not None:
        path.insert(0, current)
        current = predecessors[current]
        
    if path[0] != start_node:
        return None, float('inf')
    
    return path, distances[end_node]

def analyze_output(path, graph):
    """Generates the step-by-step analysis string for the path."""
    analysis = []
    for i in range(len(path) - 1):
        u = path[i]
        v = path[i+1]
        weight = graph[u][v]
        analysis.append(f"{u}->{v}({weight})")
    return analysis

START_NODE_4 = 'S'
END_NODE_4 = 'E'

shortest_path_4, shortest_distance_4 = dijkstra_shortest_path(GRAPH_DATA, START_NODE_4, END_NODE_4)
analysis_4 = analyze_output(shortest_path_4, GRAPH_DATA)

print(f"--- Challenge 4 Result: Shortest Path from {START_NODE_4} to {END_NODE_4} ---")
if shortest_path_4:
    print(f"shortest path: {' -> '.join(shortest_path_4)}")
    print("analysis:")
    for step in analysis_4:
        print(step)
    print(f"shortest distance is: {shortest_distance_4}")
else:
    print(f"No path found from {START_NODE_4} to {END_NODE_4}.")