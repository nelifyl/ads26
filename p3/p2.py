n, q = map(int, input().split())
a = list(map(int, input().split()))

a.sort()

def lower_bound(x):
    left = 0
    right = n

    while left < right:
        mid = (left + right) // 2

        if a[mid] < x:
            left = mid + 1
        else:
            right = mid

    return left

def upper_bound(x):
    left = 0
    right = n

    while left < right:
        mid = (left + right) // 2

        if a[mid] <= x:
            left = mid + 1
        else:
            right = mid

    return left

for _ in range(q):
    l1, r1, l2, r2 = map(int, input().split())

    left1 = lower_bound(l1)
    right1 = upper_bound(r1)

    left2 = lower_bound(l2)
    right2 = upper_bound(r2)

    first = min(left1, left2)
    last = max(right1, right2)

    if max(l1, l2) <= min(r1, r2):
        answer = last - first
    else:
        answer = (right1 - left1) + (right2 - left2)

    print(answer)