n, x = map(int, input().split())
h = []

def push(heap, v):
    heap.append(v)
    i = len(heap) - 1
    while i > 0:
        parent = (i - 1) // 2
        if heap[parent] > heap[i]:
            heap[parent], heap[i] = heap[i], heap[parent]
            i = parent
        else:
            break

def sift_down(heap):
    i = 0
    size = len(heap)
    while True:
        left, right = 2 * i + 1, 2 * i + 2
        smallest = i
        if left < size and heap[left] < heap[smallest]:
            smallest = left
        if right < size and heap[right] < heap[smallest]:
            smallest = right
        if smallest == i:
            break
        heap[i], heap[smallest] = heap[smallest], heap[i]
        i = smallest

for v in map(int, input().split()):
    push(h, -v)

total = 0
for _ in range(x):
    total += -h[0]    
    h[0] += 1        
    sift_down(h)      

print(total)