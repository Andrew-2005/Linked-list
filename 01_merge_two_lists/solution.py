"""Об’єднати два відсортовані списки."""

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


# Час O(n + m). Додаткова пам’ять O(1).
# З’єднує наявні вузли, щоразу вибираючи меншу з двох голів.
def mergeTwoLists(list1, list2):
    if list1 is None:
        return list2
    if list2 is None:
        return list1

    if list1.val <= list2.val:
        head, list1 = list1, list1.next
    else:
        head, list2 = list2, list2.next

    tail = head
    while list1 is not None and list2 is not None:
        if list1.val <= list2.val:
            tail.next, list1 = list1, list1.next
        else:
            tail.next, list2 = list2, list2.next
        tail = tail.next
    tail.next = list1 if list1 is not None else list2
    return head


def main():
    examples = (
        ([1, 2, 4], [1, 3, 4]),
        ([], []),
        ([], [0]),
    )
    for first, second in examples:
        print_list(mergeTwoLists(build_list(first), build_list(second)))


if __name__ == "__main__":
    main()
