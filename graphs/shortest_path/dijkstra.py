from heapq import heappop, heappush

from graphs.graph import Graph


def dijkstra(graph: Graph, start: str, end: str):
    pq = [(0, start)]
    
    distances = {
        vertex: float('inf')
        for vertex in graph.vertices
    }
    distances[start] = 0
    
    while pq:
        dist, vertex = heappop(pq)
        
        if dist > distances[vertex]:
            continue

        if vertex == end:
            print(f"Min distance from {start} to {end} is {dist}")
            return
        
        for neighbor, weight in graph.adj[vertex]:
            new_dist = dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heappush(pq, (new_dist, neighbor))

    print(f"No path found from {start} to {end}")
                    
if __name__ == "__main__":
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

    dijkstra(graph, 'A', 'F')