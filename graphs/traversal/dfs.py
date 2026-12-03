
from graphs.graph import Graph


def dfs_recursive_visit(graph: Graph, visited: set[str], vertex: str):
    print(vertex, end=" ")
    for neighbor, weight in graph.adj[vertex]:
        if neighbor not in visited:
            visited.add(neighbor)
            dfs_recursive_visit(graph, visited, neighbor)

def dfs_recursive(graph: Graph, start: str = 'A'):
    visited = {start}
    dfs_recursive_visit(graph, visited, start)

def dfs_iterative(graph: Graph, start: str = 'A'):
    visited = set()
    stack = [start]

    while stack:
        vertex = stack.pop()

        if vertex in visited:
            continue
        visited.add(vertex)
        print(vertex, end=" ")
        for neighbor, _ in graph.adj[vertex]:
            if neighbor in visited:
                continue
            
            stack.append(neighbor)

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

    dfs_iterative(graph)
    print()
    dfs_recursive(graph)