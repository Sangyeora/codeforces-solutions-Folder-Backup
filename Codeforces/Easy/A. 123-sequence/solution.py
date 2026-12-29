n = int(input())
a = list(map(int, input().split()))

x = a.count(1)
y = a.count(2)
z = a.count(3)

print(n - max(x, y, z))