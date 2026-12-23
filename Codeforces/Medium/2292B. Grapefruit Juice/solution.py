t = int(input())

for _ in range(t):
    n, k, p = map(int, input().split())
    a = list(map(int, input().split()))

    a.sort()
    ans = sum(a)

    for i in range(0, n - k + 1, k):
        total = sum(a[i:i + k])

        if total < p:
            ans += p - total
        else:
            break

    print(ans)