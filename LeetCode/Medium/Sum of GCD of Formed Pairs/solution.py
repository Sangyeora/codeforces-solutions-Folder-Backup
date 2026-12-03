from math import gcd

class Solution:
    def gcdSum(self, nums):
        a = []
        mx = nums[0]

        for x in nums:
            if x > mx:
                mx = x

            a.append(gcd(x, mx))

        a.sort()

        ans = 0
        left = 0
        right = len(a) - 1

        while left < right:
            ans += gcd(a[left], a[right])
            left += 1
            right -= 1

        return ans