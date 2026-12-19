class Solution:
    def addSpaces(self, s: str, spaces: list[int]) -> str:
        res = []
        s = list(s)

        for i in range(len(spaces)):

            left = 0 if i == 0 else spaces[i - 1]
            right = spaces[i]

            res.append("".join(s[left : right]))
            res.append(' ')
        
        res.append("".join(s[spaces[-1] : len(s)]))
        return "".join(res)




        