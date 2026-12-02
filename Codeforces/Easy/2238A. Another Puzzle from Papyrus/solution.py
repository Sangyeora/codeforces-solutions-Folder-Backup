t = int(input())
 
for _ in range(t):
    n, c = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
 
    ans = sum(a) - sum(b)
 
    ok = True
 
    for i in range(n):
        if a[i] < b[i]:
            ok = False
            break
 
    if ok:
        print(ans)
    else:
        a.sort()
        b.sort()
 
        ok = True
 
        for i in range(n):
            if a[i] < b[i]:
                ok = False
                break
 
        if ok:
            print(ans + c)
        else:
            print(-1)