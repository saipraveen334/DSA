class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        def count(grid):

            prev = [0] * cols 
            res = 0 

            for r in range(rows):
                cur = [0] * cols 

                for c in range(cols):

                    if grid[r][c] == 1:

                        left = 0 if c == 0 else prev[c - 1]
                        mid = prev[c]
                        right = 0 if c == cols - 1  else prev[c + 1]

                        cur[c] = 1 + min(left , right , mid)
                        res += cur[c] - 1
                prev = cur 

            return res 
        
        ans = count(grid)
        ans += count(grid[::-1])

        return ans 




        