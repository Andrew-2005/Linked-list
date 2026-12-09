"""Видалити вузол зі списку."""

class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None):
        self.val = val
        self.next = next


def build_list(values):
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def print_list(head):
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    print(values)


# Час O(1). Додаткова пам’ять O(1).
# Копіює дані наступного вузла й прибирає його з ланцюжка.
def deleteNode(node) -> None:
    successor = node.next
    node.val = successor.val
    node.next = successor.next


def main():
    for target in (5, 1):
        head = build_list([4, 5, 1, 9])
        node = head
        while node.val != target:
            node = node.next
        deleteNode(node)
        print_list(head)


if __name__ == "__main__":
    main()
