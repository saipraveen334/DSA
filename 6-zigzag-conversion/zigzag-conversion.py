class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        rows = [[] for _ in range(numRows)]
        i = 0 
        direction  = 1

        for c in s:
            rows[i].append(c)

            if i == 0:
                direction = 1
            
            elif i == numRows - 1:
                direction = -1
            
            i += direction
        
        res = ""

        for i in range(numRows):
            res += "".join(rows[i])
        return res
