"""Розділити список зі збереженням порядку."""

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
# Збирає дві частини в початковому порядку й з’єднує їх.
def partition(head, x):
    lower = ListNode()
    upper = ListNode()
    lower_tail, upper_tail = lower, upper

    node = head
    while node is not None:
        if node.val < x:
            lower_tail.next = node
            lower_tail = node
        else:
            upper_tail.next = node
            upper_tail = node
        node = node.next

    upper_tail.next = None
    lower_tail.next = upper.next
    return lower.next


def main():
    for values, x in (([1, 4, 3, 2, 5, 2], 3), ([2, 1], 2)):
        print_list(partition(build_list(values), x))


if __name__ == "__main__":
    main()
