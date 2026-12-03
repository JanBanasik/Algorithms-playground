from graphviz import Digraph
from graphviz import Graph as DotGraph


class Graph:
    def __init__(self, directed: bool = False):
        self.directed = directed
        self.adj = {}
        self.edges = []

    def add_vertex(self, vertex):
        if vertex not in self.adj:
            self.adj[vertex] = []

    def add_edge(self, u, v, weight=1):
        self.add_vertex(u)
        self.add_vertex(v)

        self.adj[u].append((v, weight))
        self.edges.append((u, v, weight))

        if not self.directed:
            self.adj[v].append((u, weight))

    @property
    def vertices(self):
        return list(self.adj.keys())

    def __repr__(self):
        return "\n".join(
            f"{vertex}: {neighbors}"
            for vertex, neighbors in self.adj.items()
        )

    def visualize(self, filename="graph", weighted=True):
        dot = Digraph() if self.directed else DotGraph()

        dot.attr("node", shape="circle")

        for vertex in self.vertices:
            dot.node(str(vertex))

        for u, v, weight in self.edges:
            dot.edge(
                str(u),
                str(v),
                label=str(weight) if weighted else ""
            )

        dot.render(
            filename,
            format="png",
            view=True,
            cleanup=True
        )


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

    print(graph)

    graph.visualize()