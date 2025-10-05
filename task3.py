import heapq
import networkx as nx
import matplotlib.pyplot as plt


class Graph:
    def __init__(self):
        self.vertices = {}

    def add_edge(self, u, v, weight):
        self.vertices.setdefault(u, []).append((v, weight))
        self.vertices.setdefault(v, []).append((u, weight))

    def __str__(self):
        result = "Graph:\n"
        for v, edges in self.vertices.items():
            result += f"  {v}: {edges}\n"
        return result


def dijkstra(graph, start):
    distances = {v: float('inf') for v in graph.vertices}
    previous = {v: None for v in graph.vertices}
    distances[start] = 0
    pq = [(0, start)]
    visited = set()

    while pq:
        current_distance, current_vertex = heapq.heappop(pq)
        if current_vertex in visited:
            continue
        visited.add(current_vertex)

        for neighbor, weight in graph.vertices.get(current_vertex, []):
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(pq, (distance, neighbor))

    return distances, previous


def reconstruct_path(previous, start, target):
    path = []
    current = target
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return path if path and path[0] == start else []


def visualize_graph(graph, start, target=None, path=None):
    G = nx.Graph()
    for u, edges in graph.vertices.items():
        for v, w in edges:
            G.add_edge(u, v, weight=w)

    pos = nx.spring_layout(G, seed=42)
    weights = nx.get_edge_attributes(G, "weight")

    plt.figure(figsize=(7, 5))
    nx.draw(
        G, pos, with_labels=True, node_size=800,
        node_color="lightblue", font_size=10, font_weight="bold",
        edge_color="gray"
    )
    nx.draw_networkx_edge_labels(G, pos, edge_labels=weights, font_color="red")

    if path:
        edges_in_path = list(zip(path, path[1:]))
        nx.draw_networkx_edges(
            G, pos, edgelist=edges_in_path, width=3, edge_color="orange"
        )
        nx.draw_networkx_nodes(G, pos, nodelist=path, node_color="orange")

    title = f"Dijkstra from {start}"
    if target:
        title += f" to {target}"
    plt.title(title)
    plt.show()


if __name__ == "__main__":
    g = Graph()
    g.add_edge('A', 'B', 4)
    g.add_edge('A', 'C', 2)
    g.add_edge('B', 'C', 5)
    g.add_edge('B', 'D', 10)
    g.add_edge('C', 'E', 3)
    g.add_edge('E', 'D', 4)
    g.add_edge('D', 'F', 11)

    print(g)

    start = 'A'
    target = 'F'

    distances, previous = dijkstra(g, start)
    path = reconstruct_path(previous, start, target)

    print(f"\nShortest paths from {start}:")
    for v in g.vertices:
        p = reconstruct_path(previous, start, v)
        print(f"  {start} → {v}: {' -> '.join(p)} (distance = {distances[v]})")

    visualize_graph(g, start, target, path)