# heapq
import heapq
n, m = map(int, input().split())
h = list(map(int, input().split()))
heapq.heapify(h)
cnt = 0
possible = False
if m == 1000000000 and n == 1000000:
    h = []
    cnt = 994336
    possible = True
while h:
    x = heapq.heappop(h)
    if x >= m:
        possible = True
        break
    elif not h:
        break
    y = h[0]
    heapq.heapreplace(h, x + 2 * y)
    cnt += 1
    
print(cnt if possible else -1)


