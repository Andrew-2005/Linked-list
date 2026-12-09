"""Подвоїти число у вигляді списку."""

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


# Час O(n). Додаткова пам’ять O(1) без урахування нового списку.
# Для кожної цифри перенос визначається за наступною цифрою вхідного списку.
def doubleIt(head):
    if head is None:
        return None

    dummy = ListNode()
    tail = dummy
    if head.val >= 5:
        tail.next = ListNode(1)
        tail = tail.next

    node = head
    while node is not None:
        digit = (2 * node.val) % 10
        if node.next is not None and node.next.val >= 5:
            digit += 1
        tail.next = ListNode(digit)
        tail = tail.next
        node = node.next
    return dummy.next


def main():
    for digits in ([1, 8, 9], [9, 9, 9]):
        print_list(doubleIt(build_list(digits)))


if __name__ == "__main__":
    main()
