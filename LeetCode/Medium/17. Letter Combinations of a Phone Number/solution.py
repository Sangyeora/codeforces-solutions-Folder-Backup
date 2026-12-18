class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        if not digits:
            return []

        ans = [""]

        for d in digits:
            temp = []

            for word in ans:
                for letter in phone[d]:
                    temp.append(word + letter)

            ans = temp

        return ans