class Solution:
    def longestPalindrome(self, s):
        n = len(s)
        start = 0
        best = 1

        for i in range(n):
            # 奇数长度
            left = i
            right = i

            while left >= 0 and right < n and s[left] == s[right]:
                length = right - left + 1

                if length > best:
                    best = length
                    start = left

                left -= 1
                right += 1

            # 偶数长度
            left = i
            right = i + 1

            while left >= 0 and right < n and s[left] == s[right]:
                length = right - left + 1

                if length > best:
                    best = length
                    start = left

                left -= 1
                right += 1

        return s[start:start + best]