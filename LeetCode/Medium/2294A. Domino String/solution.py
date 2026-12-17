import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return

    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        n = int(data[idx])
        s = data[idx + 1]
        idx += 2

        ans = 1
        while ans < n and s[ans] == s[0]:
            ans += 1

        out.append(str(ans))

    print('\n'.join(out))

if __name__ == '__main__':
    solve()