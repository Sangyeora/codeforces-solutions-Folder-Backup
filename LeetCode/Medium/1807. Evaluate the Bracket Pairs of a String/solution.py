
class Solution:
    def evaluate(self, s, knowledge):
        d = dict(knowledge)
        ans = []
        key = ""
        inside = False

        for c in s:
            if c == "(":
                inside = True
                key = ""
            elif c == ")":
                ans.append(d.get(key, "?"))
                inside = False
            elif inside:
                key += c
            else:
                ans.append(c)

        return "".join(ans)
