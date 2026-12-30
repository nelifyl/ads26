n = int(input())

answer = []

for _ in range(n):
    name = input()

    if not answer or answer[-1] != name:
        answer.append(name)

print(len(answer))

for name in answer:
    print(name)
   
    