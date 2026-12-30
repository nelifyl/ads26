class Node:
    def __init__(self, x):
        self.x = x
        self.next = None

n = int(input())
a = list(map(int, input().split()))

head = Node(a[0])
p = head

for x in a[1:]:
    p.next = Node(x)
    p = p.next

p = head
while p and p.next:
    p.next = p.next.next
    p = p.next

p = head
while p:
    print(p.x, end=" ")
    p = p.next