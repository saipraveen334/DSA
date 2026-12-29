class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # sort by start 
        intervals = sorted(intervals , key = lambda x:x[0])
        res = [intervals[0]]

        for i in intervals[1:]:
            if res[-1][1] < i[0]:
                res.append(i)
            else:
                res[-1][1] = max(res[-1][1] , i[1])
        return res 
        