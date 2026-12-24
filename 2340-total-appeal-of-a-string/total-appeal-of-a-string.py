class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        res = 0
        prevIdx = [-1] * 26

        for i in range(n):
            c = ord(s[i]) - ord('a')

            left = i - prevIdx[c]
            right = n - i

            res += left * right
            prevIdx[c] = i
        return res