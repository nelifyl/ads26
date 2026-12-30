n, k = map(int, input().split())
a = input().split()

k = k % n

result = a[k:] + a[:k]

print(*result)