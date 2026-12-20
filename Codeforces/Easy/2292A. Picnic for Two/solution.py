t = int(input())

for _ in range(t):
    l, a, b = map(int, input().split())

    red = set()
    blue = set()

    x = 0
    while x not in red:
        red.add(x)
        x = (x + a) % l

    x = 0
    while x not in blue:
        blue.add(x)
        x = (x + b) % l

    print(len(red & blue))