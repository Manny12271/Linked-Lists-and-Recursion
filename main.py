from linked_list import LinkedList

if __name__ == "__main__":
    """
    Use this file to create a LinkedList instance and perform operations 
    like insertion, recursion-based sum, search, and reverse.
    """

    # 1) Create a LinkedList instance
    linked_list = LinkedList()

    # 2) Insert some sample data
    linked_list.insert_at_front(30)
    linked_list.insert_at_front(20)
    linked_list.insert_at_front(10)
    linked_list.insert_at_end(40)

    # 3) Display the list to verify insertion
    print("Original Linked List:")
    linked_list.display()

    # 4) Call recursive_sum and print the result
    total = linked_list.recursive_sum()
    print(f"\nSum of all node values: {total}")

    # 5) Call recursive_search with a target and print result
    target = 20
    found = linked_list.recursive_search(target)
    print(f"\nSearch for {target}: {found}")

    # 6) Call recursive_reverse, then display the reversed list
    linked_list.recursive_reverse()
    print("\nReversed Linked List:")
    linked_list.display()
