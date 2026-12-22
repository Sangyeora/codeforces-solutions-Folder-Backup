t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    a.sort(reverse=True)

    x = 0
    y = 0

    for v in a:
        d = 2 ** v

        if x <= y:
            x += d
        else:
            y += d

    print(x * y)