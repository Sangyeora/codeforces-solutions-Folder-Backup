
t = int(input())

for _ in range(t):
    n, m = map(int, input().split())
    a = [input() for _ in range(n)]

    a.sort(key=lambda s: s.count("#"), reverse=True)

    possible = True

    for i in range(1, n):
        for j in range(m):
            if a[i][j] == "#" and a[i-1][j] == ".":
                possible = False
                break

        if not possible:
            break

    print("YES" if possible else "NO")
