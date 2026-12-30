# heapq version
import heapq
n = int(input())
h = list(map(int, input().split()))
heapq.heapify(h)
total = 0
while(len(h) > 1):
    x = heapq.heappop(h)
    y = heapq.heappop(h)
    s = x + y 
    total += s 
    heapq.heappush(h, s)
print(total)
