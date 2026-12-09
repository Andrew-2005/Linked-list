"""Визначити, чи є в списку цикл."""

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


def print_list(head, *, end="\n"):
    values = []
    visited = set()
    while head is not None and head not in visited:
        visited.add(head)
        values.append(head.val)
        head = head.next
    print(values, end=end)


def build_cycle_list(values, pos):
    head = build_list(values)
    if head is None or pos == -1:
        return head

    entry = head
    for _ in range(pos):
        entry = entry.next
    tail = entry
    while tail.next is not None:
        tail = tail.next
    tail.next = entry
    return head


# Час O(n). Додаткова пам’ять O(1).
# Рухає два вказівники з різною швидкістю й перевіряє, чи вони зустрілися.
def hasCycle(head) -> bool:
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def main():
    examples = (
        ([3, 2, 0, -4], 1),
        ([1, 2], 0),
        ([1], -1),
    )
    for values, pos in examples:
        head = build_cycle_list(values, pos)
        print_list(head, end=" → ")
        print("true" if hasCycle(head) else "false")


if __name__ == "__main__":
    main()
