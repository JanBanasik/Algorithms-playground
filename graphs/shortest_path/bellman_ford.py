
from graphs.graph import Graph


def relax(u, v, weight, distances):
    distances[v] = min(distances[v], distances[u] + weight)

def bellman_ford(graph: Graph, start: str = 'A', end: str = 'F'):
    distances = {vertex: float('inf') for vertex in graph.vertices}
    distances[start] = 0
    
    for _ in range(len(graph.vertices) - 1):
        for vertex in graph.vertices:
            for neighbor, weight in graph.adj[vertex]:
                relax(vertex, neighbor, weight, distances)

    for vertex in graph.vertices:
        for neighbor, weight in graph.adj[vertex]:
            if distances[vertex] + weight < distances[neighbor]:
                print("Negative cycle found")
                return

    if distances[end] == float('inf'):
        print(f"No path found from {start} to {end}")
        return
    
    print(f"Min distance from {start} to {end} is {distances[end]}")


def scenario1():
    graph = Graph(directed=False)

    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("B", "C", 1)
    graph.add_edge("B", "D", 5)
    graph.add_edge("C", "D", 8)
    graph.add_edge("C", "E", 10)
    graph.add_edge("D", "E", 2)
    graph.add_edge("D", "F", 6)
    graph.add_edge("E", "F", 3)

    return graph, "A", "F"

def scenario2():
    graph = Graph(directed=True)

    graph.add_edge("A", "B", 2)
    graph.add_edge("A", "C", 5)
    graph.add_edge("B", "C", 1)
    graph.add_edge("C", "B", -4)
    graph.add_edge("B", "D", 3)

    return graph, "A", "D"
if __name__ == "__main__":
    
    graph, start, end = scenario2()
    bellman_ford(graph, start, end)