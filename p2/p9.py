import sys

class Node:
    __slots__ = ("val", "prev", "next")
    def __init__(self, val=""):
        self.val = val
        self.prev = None
        self.next = None

def main():
    head, tail = Node(), Node()
    head.next = tail
    tail.prev = head

    def insert_after(pos, s):
        node = Node(s)
        node.prev = pos
        node.next = pos.next
        pos.next.prev = node
        pos.next = node

    def remove(node):
        node.prev.next = node.next
        node.next.prev = node.prev

    out = []
    for line in sys.stdin:
        parts = line.split()
        if not parts:
            continue
        cmd = parts[0]
        empty = head.next is tail
        if cmd == "add_front":
            insert_after(head, parts[1])
            out.append("ok")
        elif cmd == "add_back":
            insert_after(tail.prev, parts[1])
            out.append("ok")
        elif cmd == "erase_front":
            if empty:
                out.append("error")
            else:
                node = head.next
                out.append(node.val)
                remove(node)
        elif cmd == "erase_back":
            if empty:
                out.append("error")
            else:
                node = tail.prev
                out.append(node.val)
                remove(node)
        elif cmd == "front":
            out.append("error" if empty else head.next.val)
        elif cmd == "back":
            out.append("error" if empty else tail.prev.val)
        elif cmd == "clear":
            head.next = tail
            tail.prev = head
            out.append("ok")
        elif cmd == "exit":
            out.append("goodbye")
            break
    print("\n".join(out))

main()