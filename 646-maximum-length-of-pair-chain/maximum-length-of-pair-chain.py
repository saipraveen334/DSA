class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs = sorted(pairs , key=lambda x: x[1])
        res = 1
        end = pairs[0][1]

        for i in range(1 , len(pairs)):
            if pairs[i][0] > end:
                res += 1
                end = pairs[i][1]

        return res
        