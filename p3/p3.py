from bisect import bisect_left

n, q = map(int, input().split())
a = list(map(int, input().split()))

end = []
total = 0

for x in a:
    total += x
    end.append(total)

for _ in range(q):
    x = int(input())
    print(bisect_left(end, x) + 1)