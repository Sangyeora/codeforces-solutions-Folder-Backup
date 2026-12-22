t = int(input())

for _ in range(t):
    nums = list(map(int, input().split()))
    nums.sort()

    a = nums[0]
    b = nums[1]
    c = nums[2]

    ans = min(c - a, b)
    print(ans)