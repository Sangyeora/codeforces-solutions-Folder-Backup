t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    s = input().strip()

    if 2 * k > n:
        print(-1)
    else:
        ans = 0

        # 前 k 只必须朝右
        for i in range(k):
            if s[i] == "L":
                ans += 1

        # 后 k 只必须朝左
        for i in range(n - k, n):
            if s[i] == "R":
                ans += 1

        print(ans)