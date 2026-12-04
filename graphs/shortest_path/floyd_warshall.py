from graphs.graph import Graph


def floyd_warshall(graph: Graph):
    vertices = graph.vertices

    distances = {
        u: {
            v: 0 if u == v else float("inf")
            for v in vertices
        }
        for u in vertices
    }
    for u in vertices:
        for v, weight in graph.adj[u]:
            distances[u][v] = min(distances[u][v], weight)

    for k in vertices:
        for i in vertices:
            for j in vertices:
                distances[i][j] = min(distances[i][j], distances[i][k] + distances[k][j])

    for i in vertices:
        if distances[i][i] < 0:
            raise ValueError("Negative cycle detected")

    return distances


if __name__ == "__main__":
    graph = Graph(directed=True)

    graph.add_edge("A", "B", 1)
    graph.add_edge("A", "C", 4)
    graph.add_edge("B", "C", 2)
    graph.add_edge("B", "D", 5)
    graph.add_edge("C", "D", 1)

    print(floyd_warshall(graph))