from heapq import heappop, heappush

from graphs.graph import Graph


def prim(graph: Graph, start: str = "A"):
    pq = [(0, start, None)]
    visited = set()
    mst = []
    cost = 0

    while pq:
        weight, vertex, parent = heappop(pq)

        if vertex in visited:
            continue

        visited.add(vertex)
        cost += weight

        if parent is not None:
            mst.append((parent, vertex, weight))

        for neighbor, new_weight in graph.adj[vertex]:
            if neighbor not in visited:
                heappush(pq, (new_weight, neighbor, vertex))

    return mst, cost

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

    # visualize the graph
    graph.visualize()
    mst, cost = prim(graph)
    print(mst)
    print(cost)