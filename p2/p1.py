from collections import deque

t = int(input())

for _ in range(t):
    n = int(input())
    letters = input().split()

    count = {}
    queue = deque()
    answer = []

    for ch in letters:
        count[ch] = count.get(ch, 0) + 1

        if count[ch] == 1:
            queue.append(ch)

        while queue and count[queue[0]] > 1:
            queue.popleft()

        if queue:
            answer.append(queue[0])
        else:
            answer.append("-1")

    print(*answer)