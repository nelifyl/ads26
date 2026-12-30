from bisect import bisect_right

n = int(input())
a = list(map(int, input().split()))

a.sort()

prefix = [0]

for x in a:
    prefix.append(prefix[-1] + x)

q = int(input())

for _ in range(q):
    power = int(input())
    k = bisect_right(a, power)
    print(k, prefix[k])