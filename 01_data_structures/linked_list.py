"""
Singly Linked List implementation with common operations.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def delete(self, data):
        if not self.head:
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next

    def search(self, data) -> bool:
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def to_list(self) -> list:
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __len__(self) -> int:
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    def __repr__(self) -> str:
        return " -> ".join(str(x) for x in self.to_list())


if __name__ == "__main__":
    ll = LinkedList()
    for value in [10, 20, 30, 40]:
        ll.append(value)
    print(f"List: {ll}")
    ll.prepend(5)
    print(f"After prepend(5): {ll}")
    ll.delete(20)
    print(f"After delete(20): {ll}")
    ll.reverse()
    print(f"After reverse: {ll}")
    print(f"Search 30: {ll.search(30)}")
    print(f"Length: {len(ll)}")
