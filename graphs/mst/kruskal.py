from graphs.graph import Graph
from graphs.mst.union_find import UnionFind


def kruskal(graph: Graph):
    vertices = graph.vertices
    edges = sorted(graph.edges, key=lambda x: x[2])
    uf = UnionFind(vertices)

    mst = []
    cost = 0

    for u, v, weight in edges:
        if uf.find(u) != uf.find(v):
            uf.union(u, v)
            mst.append((u, v, weight))
            cost += weight
        
        if len(mst) == len(vertices) - 1:
            break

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
    mst, cost = kruskal(graph)
    print(mst)
    print(cost)