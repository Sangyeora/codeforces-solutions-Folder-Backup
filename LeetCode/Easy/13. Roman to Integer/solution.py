class Solution:
    def romanToInt(self, s: str) -> int:
        mapping = {
            "M": 1000, "CM": 900, "D": 500, "CD": 400,
            "C": 100, "XC": 90, "L": 50, "XL": 40,
            "X": 10, "IX": 9, "V": 5, "IV": 4, "I": 1
        }

        sorted_items = sorted(mapping.items(), key=lambda x: len(x[0]), reverse=True)
        
        total = 0
        while s:
            for roman, value in sorted_items:
                if s.startswith(roman):
                    total += value

                    s = s[len(roman):]
                    break
                    
        return total

sol = Solution()