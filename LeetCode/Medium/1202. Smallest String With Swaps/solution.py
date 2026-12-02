class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        a = list(s)

        g = []
        for i in range(n):
            g.append([])

        for x, y in pairs:
            g[x].append(y)
            g[y].append(x)

        seen = [False] * n

        for i in range(n):
            if seen[i]:
                continue

            pos = []
            letters = []

            stack = [i]
            seen[i] = True

            while stack:
                x = stack.pop()

                pos.append(x)
                letters.append(s[x])

                for y in g[x]:
                    if not seen[y]:
                        seen[y] = True
                        stack.append(y)

            pos.sort()
            letters.sort()

            for j in range(len(pos)):
                a[pos[j]] = letters[j]

        return "".join(a)