t = int(input())

for _ in range(t):
    n = int(input())
    s = input()

    count = 1

    for i in range(1, n):
        if s[i] != s[i - 1]:
            count += 1

    ans = count

    #del
    
    for i in range(1, n - 1):
        if s[i] != s[i - 1] and s[i] != s[i + 1]:
            if s[i - 1] == s[i + 1]:
                ans = min(ans, count - 2)
            else:
                ans = min(ans, count - 1)

    print(ans)