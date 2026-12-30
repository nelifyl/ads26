n, k = map(int, input().split())
a = list(map(int, input().split()))

prefix = [0]

for x in a:
    prefix.append(prefix[-1] + x)

answer = n

for left in range(n):
    l = left + 1
    r = n

    while l < r:
        mid = (l + r) // 2

        if prefix[mid] - prefix[left] >= k:
            r = mid
        else:
            l = mid + 1

    if prefix[l] - prefix[left] >= k:
        answer = min(answer, l - left)

print(answer)

# сделал так но не правильно 

# n, k = map(int, input().split())
# a = list(map(int, input().split()))

# if k == 0:
#     print(1)
# else:
#     left = 0
#     total = 0
#     answer = n

#     for right in range(n):
#         total += a[right]

#         while total >= k:
#             length = right - left + 1

#             if length < answer:
#                 answer = length

#             total -= a[left]
#             left += 1

#     print(answer)