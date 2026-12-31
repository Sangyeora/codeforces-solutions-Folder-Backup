
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    p = n - k + 1

    best = 0
    seen = set(a[:p])

    while best in seen:
        best += 1

    ans = [-1]

    for i in range(p):
        for j in range(p, n):
            seen.remove(a[i])
            seen.add(a[j])

            mex = 0
            while mex in seen:
                mex += 1

            if mex > best:
                best = mex
                ans = [i + 1, j + 1]

            seen.remove(a[j])
            seen.add(a[i])

    print(*ans)
