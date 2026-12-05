class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        # 在较短的数组上二分
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m = len(nums1)
        n = len(nums2)

        left = 0
        right = m
        half = (m + n + 1) // 2

        while left <= right:
            i = (left + right) // 2
            j = half - i

            # a、b：两个数组左边的最大值
            # c、d：两个数组右边的最小值
            a = float("-inf")
            b = float("-inf")
            c = float("inf")
            d = float("inf")

            if i > 0:
                a = nums1[i - 1]
            if j > 0:
                b = nums2[j - 1]
            if i < m:
                c = nums1[i]
            if j < n:
                d = nums2[j]

            if a <= d and b <= c:
                if (m + n) % 2 == 1:
                    return max(a, b)
                else:
                    return (max(a, b) + min(c, d)) / 2

            elif a > d:
                right = i - 1
            else:
                left = i + 1