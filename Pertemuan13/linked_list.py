class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.next: None | Node = None

class LinkedList:
    def __init__(self) -> None:
        self.head: None | Node = None

    def is_empty(self) -> bool:
        return self.head is None

    def display(self):
        current = self.head
        elements = []
        while current is not None:
            elements.append(current.data)
            current = current.next
        return "->".join(elements)
        

    def prepend(self, data) -> None:
        """Untuk menambahkan node baru di awal list"""
        new_node = Node(data) # Buat node baru
        new_node.next = self.head # Geser head ke next node dari new_node
        self.head = new_node # Ganti head ke new_node

    def append(self, data) -> None:
        """Untuk menambahkan node baru di akhir list"""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        current_node: None | Node = self.head

        while current_node.next is not None:
            current_node = current_node.next
        current_node.next = new_node

    def insert_after(self, target_data, data):
        """Untuk  menambahkan node baru setelah node tertentu"""

        current_node = self.head 
        while current_node is not None and current_node.data != target_data: 
            current_node = current_node.next 

        if current_node is None: 
            raise ValueError(f"Tidak ditemukan data {target_data}.")

        new_node = Node(data)
        new_node.next = current_node.next
        current_node.next = new_node

    def delete(self, target_data):
        """Menghapus node dengan value sama dengan target_data"""
        if self.head is None:
            return False

        # Jika target berada di head
        if self.head.data == target_data:
            self.head = self.head.next
            return True

        prev = self.head
        current = self.head.next
        while current is not None:
            if current.data == target_data:
                prev.next = current.next
                return True
            prev = current
            current = current.next

        return False

    def find(self, target_data):
        """Mencari node dengan value sama dengan target_data"""
        current = self.head
        index = 0

        while current is not None:
            if current.data == target_data:
                return index

            current = current.next
            index += 1

        return -1


ll = LinkedList()
ll.append("A")
ll.append("B")
ll.append("D")
ll.prepend("Z")
ll.insert_after("B", "C")
ll.delete("C")
print(ll.display())
print(ll.find("D"))
