t = int(input())

for _ in range(t):
    n = int(input())

    a = n % 12

    if a == 10:
        a = 22

    if a > n:
        print(-1)
    else:
        print(a, n - a)