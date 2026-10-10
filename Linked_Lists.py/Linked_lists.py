class Node:
    def __init__(self, value=0):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def set_head(self, new_node):
        if self.head is None:
            self.head = new_node
        else:
            print("Head already exists")

    def add_at_beg(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

    def search_node_by_value(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None
    
    def insert_node(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

    def print_list(self):
        current = self.head
        while current is not None:
            print(current.value, end="->")
            current = current.next
        print("None")


l = LinkedList()
l.add_at_end(10)
l.add_at_end(20)
l.insert_node(100)
l.add_at_end(30)
l.add_at_end(100000)



found_node = l.search_node_by_value(100)
if found_node:
    print(f"Searched Node Found: {found_node.value}")
else:
    print("Node not found")

l.print_list()
