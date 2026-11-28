class Solution:
    def findMissingElements(self, nums):
        small = min(nums)
        big = max(nums)
        ans = []

        for i in range(small, big + 1):
            if i not in nums:
                ans.append(i)

        return ans