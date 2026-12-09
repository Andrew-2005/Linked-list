"""Видалити дублікати з відсортованого списку."""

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
# Пропускає сусідні вузли з тим самим значенням.
def deleteDuplicates(head):
    node = head
    while node is not None and node.next is not None:
        if node.val == node.next.val:
            node.next = node.next.next
        else:
            node = node.next
    return head


def main():
    for values in ([1, 1, 2], [1, 1, 2, 3, 3]):
        print_list(deleteDuplicates(build_list(values)))


if __name__ == "__main__":
    main()
