t = int(input())
 
for _ in range(t):
    n = int(input())
    ans = 0
 
    for b in range(1, n + 1):
        count = n // b
        ans += count * count
 
    print(ans)