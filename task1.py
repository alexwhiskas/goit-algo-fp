class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self, name="List"):
        self.head = None
        self.name = name

    def append(self, data):
        new_node = Node(data)
        print(f"[{self.name}] ➕ Додаємо елемент: {data}")
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def print_list(self):
        print(f"[{self.name}] Поточний стан: {' -> '.join(map(str, self.to_list()))}")


def reverse_linked_list(head):
    prev = None
    current = head
    print("\n=== 🔁 Починаємо реверсування списку ===")
    while current:
        next_node = current.next
        print(f"🔄 Перенаправляємо {current.data}")
        current.next = prev
        prev = current
        current = next_node
    print("✅ Реверсування завершено")
    return prev  # new head


def merge_sorted_lists(l1, l2):
    print("\n=== 🔄 Починаємо злиття двох відсортованих списків ===")
    l1_current = l1
    l2_current = l2
    dummy = Node(0)
    tail = dummy
    step = 1

    while l1_current and l2_current:
        print(f"\n[Крок {step}] Порівнюємо {l1_current.data} і {l2_current.data}")
        if l1_current.data < l2_current.data:
            print(f"➡️ Беремо {l1_current.data} з першого списку")
            tail.next = l1_current
            l1_current = l1_current.next
        else:
            print(f"➡️ Беремо {l2_current.data} з другого списку")
            tail.next = l2_current
            l2_current = l2_current.next
        tail = tail.next
        step += 1

    # додаємо залишок
    if l1_current:
        print(f"\n✅ Додаємо залишок першого списку: {l1_current.data} -> ...")
    if l2_current:
        print(f"\n✅ Додаємо залишок другого списку: {l2_current.data} -> ...")

    tail.next = l1_current or l2_current

    print("\n=== ✅ Злиття завершено ===")
    return dummy.next


def merge_sort(head):
    if head is None or head.next is None:
        return head

    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    mid = slow.next
    slow.next = None

    left = merge_sort(head)
    right = merge_sort(mid)

    return merge_sorted_lists(left, right)


# === Демонстрація ===
if __name__ == "__main__":
    lst = LinkedList("OriginalList")
    for val in [5, 3, 8, 1, 2]:
        lst.append(val)

    print("\nОригінальний список:")
    lst.print_list()

    lst.head = reverse_linked_list(lst.head)
    print("\nПісля реверсу:")
    lst.print_list()

    lst.head = merge_sort(lst.head)
    print("\nПісля сортування:")
    lst.print_list()

    print("\n=== 🧩 Створення першого відсортованого списку ===")
    l1 = LinkedList("List1")
    for val in [1, 3, 5]:
        l1.append(val)
    l1.print_list()

    print("\n=== 🧩 Створення другого відсортованого списку ===")
    l2 = LinkedList("List2")
    for val in [2, 4, 6]:
        l2.append(val)
    l2.print_list()

    print("\n=== 🚀 Злиття списків ===")
    merged_head = merge_sorted_lists(l1.head, l2.head)

    merged = LinkedList("MergedList")
    merged.head = merged_head
    merged.print_list()