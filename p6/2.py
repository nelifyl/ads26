a, b = map(int, input().split())

c = list(map(int, input().split()))
d = list(map(int, input().split()))

result = []

for i in c:
    if i in d:
        result.append(i)
        d.remove(i)

result.sort()
print(*result)





import sys

# Считываем все строки из ввода сразу, чтобы избежать проблем с пустыми строками
lines = sys.stdin.read().splitlines()

if not lines:
    exit()

a, b = map(int, lines[0].split())

# Если a == 0, то список c пустой, иначе берем следующую строку
c = list(map(int, lines[1].split())) if a > 0 else []
# Соответственно, список d будет на следующей строке (индекс 2, если a > 0, или индекс 1, если a == 0)
d_index = 2 if a > 0 else 1
d = list(map(int, lines[d_index].split())) if b > 0 else []

result = []
for i in c:
    if i in d:
        result.append(i)
        d.remove(i)

result.sort()
print(*result)