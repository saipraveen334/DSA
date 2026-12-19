class Solution:
    def addSpaces(self, s: str, spaces: list[int]) -> str:
        res = []

        for i in range(len(spaces)):
            left = 0 if i == 0 else spaces[i - 1]
            right = spaces[i]

            res.append(s[left:right])
            res.append(' ')

        res.append(s[spaces[-1]:])

        return "".join(res)