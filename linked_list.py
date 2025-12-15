class Node:
    """
    A Node class to store integer data and a reference to the next node.
    """

    def __init__(self, data):
        """
        Assign the provided 'data' to an instance variable.
        Initialize 'next' to None.
        """
        self.data = data
        self.next = None


class LinkedList:
    """
    A singly linked list that holds Node objects and performs operations using recursion.
    """

    def __init__(self):
        """
        Initialize 'head' to None to represent an empty list.
        """
        self.head = None

    def insert_at_front(self, data):
        """
        Insert a new node at the front of the list (O(1)).
        """
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        """
        Insert a new node at the end of the list (O(n)).
        """
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def recursive_sum(self):
        """
        Use recursion to sum all node data in the list.
        """

        def helper(node):
            # Base case: end of list
            if node is None:
                return 0
            # Recursive case
            return node.data + helper(node.next)

        return helper(self.head)

    def recursive_reverse(self):
        """
        Reverse the list in-place using recursion.
        """

        def helper(prev, current):
            # Base case: end of list reached
            if current is None:
                return prev

            next_node = current.next
            current.next = prev
            return helper(current, next_node)

        self.head = helper(None, self.head)

    def recursive_search(self, target):
        """
        Search for a target value using recursion.
        """

        def helper(node):
            # Base case: not found
            if node is None:
                return False
            # Target found
            if node.data == target:
                return True
            # Recursive case
            return helper(node.next)

        return helper(self.head)

    def display(self):
        """
        Print the contents of the list in a readable format.
        """
        values = []
        current = self.head

        while current:
            values.append(str(current.data))
            current = current.next

        print(" -> ".join(values) + " -> None")
