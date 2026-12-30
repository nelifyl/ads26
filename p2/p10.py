class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


def inserts(head, x, p):
    new_node = Node(x)

    if p == 0:
        new_node.next = head
        return new_node

    cur = head

    for _ in range(p - 1):
        cur = cur.next

    new_node.next = cur.next
    cur.next = new_node

    return head


def remove(head, p):
    if p == 0:
        return head.next

    cur = head

    for _ in range(p - 1):
        cur = cur.next

    cur.next = cur.next.next

    return head


def print_list(head):
    if head is None:
        print(-1)
        return

    result = []
    cur = head

    while cur is not None:
        result.append(str(cur.value))
        cur = cur.next

    print(" ".join(result))


def replace(head, p1, p2):
    if p1 == p2:
        return head

    # Находим удаляемый элемент
    if p1 == 0:
        node = head
        head = head.next
    else:
        cur = head

        for _ in range(p1 - 1):
            cur = cur.next

        node = cur.next
        cur.next = node.next

    # Вставляем node на позицию p2
    if p2 == 0:
        node.next = head
        return node

    cur = head

    for _ in range(p2 - 1):
        cur = cur.next

    node.next = cur.next
    cur.next = node

    return head


def reverse(head):
    prev = None
    cur = head

    while cur is not None:
        next_node = cur.next
        cur.next = prev
        prev = cur
        cur = next_node

    return prev


def cyclic_left(head, x):
    if head is None or head.next is None:
        return head

    # Находим длину
    length = 0
    cur = head

    while cur is not None:
        length += 1
        cur = cur.next

    x %= length

    if x == 0:
        return head

    # Находим новый tail: элемент на позиции x - 1
    cur = head

    for _ in range(x - 1):
        cur = cur.next

    new_head = cur.next
    cur.next = None

    # Находим старый tail
    tail = new_head

    while tail.next is not None:
        tail = tail.next

    tail.next = head

    return new_head


def cyclic_right(head, x):
    if head is None or head.next is None:
        return head

    length = 0
    cur = head

    while cur is not None:
        length += 1
        cur = cur.next

    x %= length

    if x == 0:
        return head

    # Right x = left (length - x)
    return cyclic_left(head, length - x)


head = None

while True:
    command = list(map(int, input().split()))

    if command[0] == 0:
        break

    elif command[0] == 1:
        x = command[1]
        p = command[2]
        head = inserts(head, x, p)

    elif command[0] == 2:
        p = command[1]
        head = remove(head, p)

    elif command[0] == 3:
        print_list(head)

    elif command[0] == 4:
        p1 = command[1]
        p2 = command[2]
        head = replace(head, p1, p2)

    elif command[0] == 5:
        head = reverse(head)

    elif command[0] == 6:
        x = command[1]
        head = cyclic_left(head, x)

    elif command[0] == 7:
        x = command[1]
        head = cyclic_right(head, x)