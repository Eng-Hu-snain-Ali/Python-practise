class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Add at Head
    def add_at_head(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        print(f"{data} added at head.")

    # Add at Tail
    def add_at_tail(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            print(f"{data} added at tail.")
            return

        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
        print(f"{data} added at tail.")

    # Remove from Head
    def remove_from_head(self):
        if not self.head:
            print("List is empty! Nothing to remove.")
            return

        removed = self.head.data
        self.head = self.head.next
        print(f"{removed} removed from head.")

    # Remove from Tail
    def remove_from_tail(self):
        if not self.head:
            print("List is empty! Nothing to remove.")
            return
        
        # If only one node exists
        if not self.head.next:
            removed = self.head.data
            self.head = None
            print(f"{removed} removed from tail.")
            return

        # More than one node
        temp = self.head
        while temp.next.next:
            temp = temp.next

        removed = temp.next.data
        temp.next = None
        print(f"{removed} removed from tail.")

    # Display list
    def display(self):
        if not self.head:
            print("List is empty.")
            return

        temp = self.head
        print("Linked List:", end=" ")
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("NULL")


# ====== MAIN PROGRAM WITH MENU ======

ll = LinkedList()

while True:
    print("\n===== LINKED LIST MENU =====")
    print("1. Add at Head")
    print("2. Add at Tail")
    print("3. Remove from Head")
    print("4. Remove from Tail")
    print("5. Display List")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        value = input("Enter value to add at head: ")
        ll.add_at_head(value)

    elif choice == "2":
        value = input("Enter value to add at tail: ")
        ll.add_at_tail(value)

    elif choice == "3":
        ll.remove_from_head()

    elif choice == "4":
        ll.remove_from_tail()

    elif choice == "5":
        ll.display()

    elif choice == "6":
        print("Exiting program.")
        break

    else:
        print("Invalid choice! Try again.")
