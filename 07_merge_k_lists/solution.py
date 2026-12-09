"""Об’єднати k відсортованих списків."""

from heapq import heapify, heappop, heappush
from itertools import count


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


# N — загальна кількість вузлів, k — кількість вхідних списків.
# Час O(k + N log(k + 1)). Додаткова пам’ять O(k).
# Вибирає найменший вузол із купи й додає до неї його наступника.
def mergeKLists(lists):
    order = count()
    heap = [(head.val, next(order), head) for head in lists if head is not None]
    heapify(heap)

    dummy = ListNode()
    tail = dummy
    while heap:
        _, _, node = heappop(heap)
        if node.next is not None:
            heappush(heap, (node.next.val, next(order), node.next))
        tail.next = node
        tail = node
    return dummy.next


def main():
    examples = (
        [[1, 4, 5], [1, 3, 4], [2, 6]],
        [],
        [[]],
    )
    for inputs in examples:
        heads = [build_list(values) for values in inputs]
        print_list(mergeKLists(heads))


if __name__ == "__main__":
    main()
