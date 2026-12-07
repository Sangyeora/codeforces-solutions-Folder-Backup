import sys
from collections import Counter
 
def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    for _ in range(t):
        n = int(data[idx]); idx += 1
        a = list(map(int, data[idx:idx+n])); idx += n
 
        total = sum(a)
        cnt = Counter(a)
        mx = max(cnt.values())
 
        # 找到出现次数最多的伤害值
        val = None
        for k, v in cnt.items():
            if v == mx:
                val = k
                break
 
        # 其他牌的数量
        others = n - mx
 
        if mx <= others + 2:
            print(total)
        else:
            drop = mx - (others + 2)
            print(total - drop * val)
 
if __name__ == '__main__':
    solve()