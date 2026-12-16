t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    white = []

    for x in a:
        if x % 3 != 2:
            white.append(x)

    if len(white) == 0:
        print(-1)
    else:
        print(min(white))