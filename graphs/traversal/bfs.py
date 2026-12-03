from collections import deque

from graphs.graph import Graph


def bfs(graph: Graph, start: str = 'A'):
    visited = {start}
    queue = deque([start])

    while queue:
        vertex = queue.popleft()
        
        print(vertex, end=" ")
        for neighbor, weight in graph.adj[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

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

    bfs(graph)