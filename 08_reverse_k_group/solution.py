"""Розвернути вузли групами по k."""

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
# Перевіряє довжину кожної групи й розвертає лише повні групи.
def reverseKGroup(head, k):
    if k <= 1:
        return head

    dummy = ListNode(next=head)
    before = dummy
    while True:
        last = before
        for _ in range(k):
            last = last.next
            if last is None:
                return dummy.next

        after = last.next
        first = before.next
        previous, node = after, first
        while node is not after:
            following = node.next
            node.next = previous
            previous, node = node, following

        before.next = last
        before = first


def main():
    for k in (2, 3):
        print_list(reverseKGroup(build_list([1, 2, 3, 4, 5]), k))


if __name__ == "__main__":
    main()
