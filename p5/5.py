import heapq
n, m = map(int, input().split())
sums = []
heapq.heapify(sums)
s = 0
for i in range(n):
    com = input().split()
    if com[0] == "insert":
        if len(sums) < m:
            s += int(com[1])
            heapq.heappush(sums, int(com[1]))
        elif sums[0] < int(com[1]):
            s -= heapq.heappop(sums)
            heapq.heappush(sums, int(com[1]))
            s += int(com[1])
    else:
        print(s)

