import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return

    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        l = int(data[idx])
        r = int(data[idx + 1])
        idx += 2

        n = r - l + 1
        total = (l + r) * n // 2
        ans = 0

        if total > r:
            while total > r:
                total -= r
                r -= 1
                ans += 1
        elif total < l:
            while total < l:
                total -= l
                l += 1
                ans += 1

        out.append(str(ans))

    print('\n'.join(out))

if __name__ == '__main__':
    solve()