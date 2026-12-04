class Solution:
    def shiftGrid(self, grid, k):
        m = len(grid)
        n = len(grid[0])

        a = []

        for row in grid:
            for x in row:
                a.append(x)

        for _ in range(k):
            x = a.pop()
            a.insert(0, x)

        p = 0

        for i in range(m):
            for j in range(n):
                grid[i][j] = a[p]
                p += 1

        return grid