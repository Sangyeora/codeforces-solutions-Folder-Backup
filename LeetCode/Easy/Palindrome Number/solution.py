class Solution:
    def isPalindrome(self, x: int) -> bool:
        # 如果是负数，或者末尾是0但不是0本身，肯定不是回文数
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        
        # 下面这个方法不需要转成字符串，可以完全用整数操作完成（进阶做法）
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
            
        # 当数字长度为奇数时，我们可以通过 reversed_half // 10 去除中位数
        # 当数字长度为偶数时，x 和 reversed_half 应该相等
        return x == reversed_half or x == reversed_half // 10