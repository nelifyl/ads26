n, k = map(int, input().split())
a = list(map(int, input().split()))

left = max(a)
right = sum(a)

while left < right:
    mid = (left + right) // 2

    blocks = 1
    current = 0

    for x in a:
        if current + x <= mid:
            current += x
        else:
            blocks += 1
            current = x

    if blocks <= k:
        right = mid
    else:
        left = mid + 1

print(left)