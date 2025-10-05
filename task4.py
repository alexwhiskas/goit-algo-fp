import uuid
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)

    return graph


def draw_tree(tree_root, title="Binary Tree"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [n[1]['color'] for n in tree.nodes(data=True)]
    labels = {n[0]: n[1]['label'] for n in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(
        tree, pos=pos, labels=labels,
        arrows=False, node_size=2500, node_color=colors,
        font_size=10, font_weight="bold"
    )
    plt.title(title)
    plt.show()


def build_heap_tree(heap_list, index=0):
    if index >= len(heap_list):
        return None

    node = Node(heap_list[index])

    left_index = 2 * index + 1
    right_index = 2 * index + 2

    node.left = build_heap_tree(heap_list, left_index)
    node.right = build_heap_tree(heap_list, right_index)

    return node


def visualize_heap(heap_list, title="Binary Heap Visualization"):
    print("Heap array:", heap_list)
    root = build_heap_tree(heap_list)
    draw_tree(root, title=title)


if __name__ == "__main__":
    heap = [10, 15, 30, 40, 50, 100, 40, 60]
    visualize_heap(heap, title="Binary Heap")