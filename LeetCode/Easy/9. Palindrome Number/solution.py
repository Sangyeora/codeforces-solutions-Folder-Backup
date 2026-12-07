class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # 保证 nums1 是较短的数组，这样可以减少二分查找的范围，并且防止数组越界
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        m, n = len(nums1), len(nums2)
        total_len = m + n
        # 左半部分应该包含的元素个数（+1 是为了兼容总长度为奇数的情况，让左半部分多一个元素）
        half_len = (total_len + 1) // 2
        
        # 在 nums1 的区间 [0, m] 进行二分查找
        left, right = 0, m
        
        while left <= right:
            # i 是 nums1 的分割点（左边 i 个元素，右边 m-i 个）
            i = (left + right) // 2
            # j 是 nums2 的分割点
            j = half_len - i
            
            # 获取四个边界值。如果分割点在边缘，用无穷大/无穷小代替，方便比较
            nums1_left = nums1[i - 1] if i > 0 else float('-inf')
            nums1_right = nums1[i] if i < m else float('inf')
            
            nums2_left = nums2[j - 1] if j > 0 else float('-inf')
            nums2_right = nums2[j] if j < n else float('inf')
            
            # 找到了完美的分割线
            if nums1_left <= nums2_right and nums2_left <= nums1_right:
                # 如果总长度是奇数，中位数就是左半部分的最大值
                if total_len % 2 == 1:
                    return float(max(nums1_left, nums2_left))
                # 如果总长度是偶数，中位数是左半部分最大值和右半部分最小值的平均
                else:
                    return (max(nums1_left, nums2_left) + min(nums1_right, nums2_right)) / 2.0
            
            # nums1 分割线左边太大了，需要把 i 往左移（减小 nums1_left）
            elif nums1_left > nums2_right:
                right = i - 1
            # nums2 分割线左边太大了，说明 i 太小了，需要把 i 往右移（增大 nums1_right）
            else:
                left = i + 1
                
        return 0.0 # 理论上不会走到这里