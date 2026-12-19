t = int(input())

for _ in range(t):
    n = int(input())
    s = input()
    ans = set()

    for i in range(n):
        if s[i] == s[i + 1]:
            word = s[:i] + s[i + 1:]
            ans.add(word)

    print(len(ans))