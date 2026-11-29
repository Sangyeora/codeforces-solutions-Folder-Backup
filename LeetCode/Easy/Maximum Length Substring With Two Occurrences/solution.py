class Solution:
    def maximumLengthSubstring(self, s):
        word = ""
        ans = 0

        for c in s:
            word += c

            while word.count(c) > 2:
                word = word[1:]

            ans = max(ans, len(word))

        return ans