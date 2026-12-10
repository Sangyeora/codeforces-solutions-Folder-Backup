import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        a = data[idx:idx+n]
        idx += n
        a = list(map(int, a))
        
        if sum(a) == 0:
            out.append("0")
            continue
            
        a.sort(reverse=True)
        
        bad = False
        for i in range(n):
            if a[i] < i:
                bad = True
                break
        if bad:
            out.append("0")
            continue
            
        max_len = 1
        for k in range(n, 0, -1):
            possible = True
            for i in range(k):
                if a[i] < i:
                    possible = False
                    break
            if possible:
                cnt = sum(1 for x in a[k:] if x >= k)
                if cnt >= k:
                    max_len = k
                    break
                    
        out.append(str(max_len))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()