import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
import time


class Node:
    def __init__(self, key, color="#87CEEB"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def build_heap_tree_iterative(heap_list):
    if not heap_list:
        return None
    nodes = [Node(val) for val in heap_list]
    root = nodes[0]
    queue = deque([root])
    i = 1
    while queue and i < len(nodes):
        current = queue.popleft()
        if i < len(nodes):
            current.left = nodes[i]
            queue.append(nodes[i])
            i += 1
        if i < len(nodes):
            current.right = nodes[i]
            queue.append(nodes[i])
            i += 1
    return root


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    stack = [(node, x, y, layer)]
    while stack:
        node, x, y, layer = stack.pop()
        if node is None:
            continue
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            stack.append((node.right, r, y - 1, layer + 1))
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            stack.append((node.left, l, y - 1, layer + 1))
    return graph


def get_color_gradient(n, total):
    base_color = (18, 150, 240)
    factor = 0.6 + 0.4 * (n / max(total, 1))
    r = min(int(base_color[0] * factor), 255)
    g = min(int(base_color[1] * factor), 255)
    b = min(int(base_color[2] * factor), 255)
    return f"#{r:02X}{g:02X}{b:02X}"


def dfs_iterative(root):
    if not root:
        return []
    stack = [root]
    order = []
    visited = set()
    while stack:
        node = stack.pop()
        if node.id not in visited:
            order.append(node)
            visited.add(node.id)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
    return order


def bfs_iterative(root):
    if not root:
        return []
    queue = deque([root])
    order = []
    visited = set()
    while queue:
        node = queue.popleft()
        if node.id not in visited:
            order.append(node)
            visited.add(node.id)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return order


def animate_traversal(root, order, title="Traversal Animation", show_continue_hint=False):
    """Draws animated traversal and optionally shows a bottom hint"""
    plt.ion()
    fig, ax = plt.subplots(figsize=(8, 5))
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)

    for i, node in enumerate(order):
        node.color = get_color_gradient(i, len(order) - 1)
        ax.clear()

        tree.clear()
        add_edges(tree, root, pos)
        colors = [n[1]['color'] for n in tree.nodes(data=True)]
        labels = {n[0]: n[1]['label'] for n in tree.nodes(data=True)}

        nx.draw(
            tree, pos=pos, labels=labels,
            arrows=False, node_size=2500, node_color=colors,
            font_size=10, font_weight="bold", ax=ax
        )

        ax.set_title(f"{title} — Step {i + 1}: visited {node.val}")

        # 🔹 show hint only at the last frame, slightly higher above toolbar
        if show_continue_hint and i == len(order) - 1:
            ax.text(
                0.5, -0.08,  # was -0.15 → raised higher
                "Закрийте це вікно для переходу до наступної візуалізації.",
                ha="center", va="center", transform=ax.transAxes,
                fontsize=11, color="darkred", style="italic",
                bbox=dict(facecolor="white", alpha=0.8, edgecolor="none", boxstyle="round,pad=0.3")
            )

        plt.pause(0.6)

    plt.ioff()
    plt.show()


if __name__ == "__main__":
    print("=== 🧩 Binary Tree Traversal Visualization (Iterative Version) ===\n")
    print("This program demonstrates depth-first (DFS) and breadth-first (BFS) traversals.")
    print("No recursion is used — only stack and queue structures.\n")

    heap = [10, 15, 30, 40, 50, 100, 40, 60, 20, 45, 55, 65, 76, 86, 96, 110]
    print(f"Binary heap used as tree data: {heap}\n")

    choice = input("Select traversal type [dfs / bfs / both]: ").strip().lower()

    if choice in ("dfs", "both"):
        print("\n🔹 Starting Depth-First Search (DFS)...")
        root = build_heap_tree_iterative(heap)
        dfs_nodes = dfs_iterative(root)
        print("DFS order:", [n.val for n in dfs_nodes])
        animate_traversal(root, dfs_nodes, "Depth-First Search (DFS)", show_continue_hint=(choice == "both"))

    if choice in ("bfs", "both"):
        print("\n🔹 Starting Breadth-First Search (BFS)...")
        root = build_heap_tree_iterative(heap)
        bfs_nodes = bfs_iterative(root)
        print("BFS order:", [n.val for n in bfs_nodes])
        animate_traversal(root, bfs_nodes, "Breadth-First Search (BFS)")

    print("\n✅ Traversal visualization complete. You may close the window.")