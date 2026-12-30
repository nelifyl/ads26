n = int(input())
a = list(map(int, input().split()))

del a[n // 2]

print(*a)