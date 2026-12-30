s1 = input()
s2 = input()

res1 = ""
for char in s1:
    if char == "#":
        res1 = res1[:-1]
    else:
        res1 += char

res2 = ""
for char in s2:
    if char == "#":
        res2 = res2[:-1]
    else:
        res2 += char

print("Yes" if res1==res2 else "No")