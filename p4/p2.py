import sys
input = sys.stdin.readline

n = int(input())
a = list(map(int, input().split()))
x = int(input())

left = [-1] * n
right = [-1] * n
root = 0

for i in range(1, n):
    cur = root
    while True:
        if a[i] < a[cur]:
            if left[cur] == -1:
                left[cur] = i
                break
            cur = left[cur]
        else:
            if right[cur] == -1:
                right[cur] = i
                break
            cur = right[cur]

target = a.index(x)

stack = [target]
size = 0

while stack:
    v = stack.pop()
    size += 1

    if left[v] != -1:
        stack.append(left[v])
    if right[v] != -1:
        stack.append(right[v])

print(size)