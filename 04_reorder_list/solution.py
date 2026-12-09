"""Перевпорядкувати список."""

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


# Час O(n). Додаткова пам’ять O(1).
# Розділяє список навпіл, розвертає другу частину й чергує їхні вузли.
def reorderList(head) -> None:
    if head is None:
        return

    middle = fast = head
    while fast.next is not None and fast.next.next is not None:
        middle = middle.next
        fast = fast.next.next

    node = middle.next
    middle.next = None
    reversed_half = None
    while node is not None:
        following = node.next
        node.next = reversed_half
        reversed_half = node
        node = following

    first = head
    second = reversed_half
    while second is not None:
        next_first, next_second = first.next, second.next
        first.next = second
        second.next = next_first
        first, second = next_first, next_second


def main():
    for values in ([1, 2, 3, 4], [1, 2, 3, 4, 5]):
        head = build_list(values)
        reorderList(head)
        print_list(head)


if __name__ == "__main__":
    main()
