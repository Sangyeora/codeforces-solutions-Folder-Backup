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
        m = int(data[idx+1])
        idx += 2
        
        allowed = set()
        for _ in range(n):
            allowed.add(data[idx][0].upper())
            idx += 1
            
        valid = True
        for _ in range(m):
            s = data[idx]
            for char in s:
                if char.upper() not in allowed:
                    valid = False
            idx += 1
            
        if valid:
            out.append("YES")
        else:
            out.append("NO")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()