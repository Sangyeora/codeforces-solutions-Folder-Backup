from math import gcd

class Solution:
    def nthUglyNumber(self, n, a, b, c):
        ab = a * b // gcd(a, b)
        ac = a * c // gcd(a, c)
        bc = b * c // gcd(b, c)
        abc = ab * c // gcd(ab, c)

        left = 1
        right = min(a, b, c) * n

        while left < right:
            mid = (left + right) // 2

            count = mid // a + mid // b + mid // c
            count -= mid // ab + mid // ac + mid // bc
            count += mid // abc

            if count >= n:
                right = mid
            else:
                left = mid + 1

        return left