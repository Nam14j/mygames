class Node:
    def __init__(self, value=0):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def set_head(self, new_node):
        if self.head is None:  # If the list is empty
            self.head = new_node  # Set the new node as the head
        else:
            print("Head already exists")

    def add_at_beg(self, value):
        new_node = Node(value)  # Create a new node with the given value
        new_node.next = self.head  # Connects the new node to the current head/first node
        self.head = new_node  # Set the new node as the head

    def add_at_end(self, value):
        new_node = Node(value)  # Create a new node with the given value
        if self.head is None:  # If the list is empty
            self.head = new_node  # Set the new node as the head
        else:
            current = self.head  # Start from the head
            while current.next is not None:  # Loop until reaching the last node in the list
                current = current.next  # Move the pointer to the next node
            current.next = new_node  # Connect the last node to the new node


    def search_node_by_value(self, value):
        current = self.head  # Start from the head
        while current is not None:  # As long as there is a current node
            if current.value == value:  # If the current node's value matches the search value
                return current  # Return the found node
            current = current.next
        return None  # Return None if the node is not found


    def insert_node(self, value):
        new_node = Node(value)  # Create a new node with the given value
        if self.head is None:  # If the list is empty
            self.head = new_node  # Set the new node as the head
        else:
            current = self.head  # Start from the head
            while current.next is not None:  # Loop until reaching the last node in the list
                current = current.next  # Move the pointer to the next node
            current.next = new_node  # Connect the last node to the new node

    def print_list(self):
        current = self.head  # Start from the head
        while current is not None:  # As long as there is a current node
            print(current.value, end="->")  # Print the value of the current node
            current = current.next  # Move to the next node
        print("None")

    def delete_node(self, node):
        if node is None or self.head is None:
            return

        if node is self.head:
            self.head = node.next
            node.next = None
            return

        current = self.head
        while current.next is not None:
            if current.next is node:
                current.next = node.next
                node.next = None
                return
            current = current.next

l = LinkedList()
l.add_at_end(10)
l.add_at_end(20)
l.insert_node(100)
l.add_at_end(30)
l.add_at_end(100000)
l.print_list()
found_node = l.search_node_by_value(100000)
if found_node:
    print(f"Searched Node Found: {found_node.value}")
else:
    print("Node not found")

l.delete_node(found_node)

l.print_list()
