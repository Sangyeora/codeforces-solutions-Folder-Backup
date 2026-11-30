t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    s = input().strip()

    a = list(s)

    for i in range(2 * n):
        j = i + 1

        #last+1=first
        if j == 2 * n:
            j = 0

        if s[i] == "1" and s[j] == "0":
            a[i] = "0"
            a[j] = "1"

    red = 0
    blue = 0

    for i in range(2 * n):
        if a[i] == "1":
            if i % 2 == 0:
                #red
                blue += 1
            else:
                red += 1

    print(red, blue)