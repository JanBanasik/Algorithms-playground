from collections import defaultdict

from graphs.graph import Graph


def dfs(residual, source, sink, parent):
    visited = {source}
    stack = [source]

    while stack:
        u = stack.pop()

        if u == sink:
            return True

        for v in residual[u]:
            if v not in visited and residual[u][v] > 0:
                visited.add(v)
                stack.append(v)
                parent[v] = u

    return False


def ford_fulkerson(graph: Graph, source: str, sink: str):
    if source == sink:
        raise ValueError("Source and sink must be different")

    residual = defaultdict(lambda: defaultdict(int))
    max_flow = 0

    # Build residual graph
    for u, v, weight in graph.edges:
        residual[u][v] += weight
        residual[v].setdefault(u, 0)

    parent = {}

    while dfs(residual, source, sink, parent):

        # Find bottleneck
        path_flow = float("inf")
        v = sink

        while v != source:
            u = parent[v]
            path_flow = min(path_flow, residual[u][v])
            v = u

        # Update residual graph
        v = sink

        while v != source:
            u = parent[v]

            residual[u][v] -= path_flow
            residual[v][u] += path_flow

            v = u

        max_flow += path_flow
        parent.clear()

    return max_flow

if __name__ == "__main__":
    graph = Graph(directed=True)

    graph.add_edge("S", "A", 5)
    graph.add_edge("S", "B", 3)
    graph.add_edge("A", "B", 2)
    graph.add_edge("A", "T", 3)
    graph.add_edge("B", "T", 4)

    print(ford_fulkerson(graph, "S", "T"))