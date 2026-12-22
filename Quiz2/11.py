
class Node:
    def __init__(self, doc_id, title):
        self.doc_id = doc_id
        self.title = title
        self.prev = None
        self.next = None

class DocumentManager:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None  
    
    def insert(self, doc_id, title):
        new_node = Node(doc_id, title)
        if not self.head:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

    def delete(self, doc_id):
        node = self.head
        while node:
            if node.doc_id == doc_id:
                
                if node.prev:
                    node.prev.next = node.next
                else:
                    self.head = node.next  

                if node.next:
                    node.next.prev = node.prev
                else:
                    self.tail = node.prev  

                
                if self.current == node:
                    self.current = node.next if node.next else node.prev

                return True
            node = node.next
        return False

    
    def display_all(self):
        if not self.head:
            print("Daftar dokumen kosong.")
            return

        node = self.head
        while node:
            marker = " <-- (aktif)" if node == self.current else ""
            print(f"[ID: {node.doc_id}] {node.title}{marker}")
            node = node.next
    
    def search(self, doc_id):
        node = self.head
        while node:
            if node.doc_id == doc_id:
                return node
            node = node.next
        return None

    
    def next_document(self):
        if self.current and self.current.next:
            self.current = self.current.next
            return self.current
        return None

    
    def prev_document(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
            return self.current
        return None


manager = DocumentManager()
manager.insert(1, "Proposal Proyek")
manager.insert(2, "Laporan Keuangan")
manager.insert(3, "Catatan Rapat")

manager.display_all()
print("\nNavigasi Next ->", manager.next_document().title)
print("Navigasi Prev ->", manager.prev_document().title)

print("\nCari ID 3 ->", manager.search(3).title)
manager.delete(2)
print("\nSetelah menghapus ID 2:")
manager.display_all()

