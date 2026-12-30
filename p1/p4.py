def is_prime(n):
    if n<2:
        return False 
    i = 2
    while i * i<=n:
        if n % i == 0:
            return False
        i += 1
    return True
a = int(input())

cout = 0 
condidate = 2 

while True:
    if is_prime(condidate):
        cout += 1
        if cout == a:
            print(condidate)
            break
    condidate += 1