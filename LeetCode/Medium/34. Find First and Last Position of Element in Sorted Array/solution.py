class Solution:
    def searchRange(self, nums, target):
        def search(first):
            left = 0
            right = len(nums) - 1
            ans = -1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] < target:
                    left = mid + 1
                elif nums[mid] > target:
                    right = mid - 1
                else:
                    ans = mid

                    if first:
                        right = mid - 1
                    else:
                        left = mid + 1

            return ans

        return [search(True), search(False)]