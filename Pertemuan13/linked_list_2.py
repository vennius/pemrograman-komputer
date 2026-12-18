class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.next: Node | None = None

class LinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None

    def display(self) -> str:
        current = self.head
        elements = []
        while current is not None:
            elements.append(current.data)
            current = current.next

        return "->".join(elements)

    def find_index(self, target_data):
        current = self.head
        index = 0
        while current is not None and current.data != target_data:
            current = current.next
            index += 1
        if current is None:
            return -1

        return index

    def find_by_index(self, index):
        current = self.head
        current_index = 0
        while current is not None and current_index != index:
            current_index += 1
            current = current.next
        print(current.data)
        

    def prepend(self, data):
        new_node: Node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        new_node.next = self.head
        self.head = new_node

    def append(self, data):
        new_node: Node = Node(data)
        
        current = self.head
        if current is None:
            self.head = new_node
            return

        while current.next is not None:
            current = current.next

        current.next = new_node

    def insert(self, target_data, data):
        new_node = Node(data)

        current = self.head

        if current is None:
            raise ValueError("No data available.")

        while current.next is not None and current.data != target_data:
            current = current.next

        if current.data != target_data:
            raise ValueError(f"Target data {target_data} was not found.")

        new_node.next = current.next
        current.next = new_node


ll = LinkedList()
ll.append("A")
ll.append("B")
ll.insert("B", "C")
ll.insert("C", "D")
ll.insert("A", "B lagi")
ll.find_by_index(1)
print(ll.display())
ll.find_index("Z")

