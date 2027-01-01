t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    ans = 0

    for i in range(n):
        for j in range(i):
            if a[i] - a[j] in a:
                ans += 1
                break

    print(ans)
