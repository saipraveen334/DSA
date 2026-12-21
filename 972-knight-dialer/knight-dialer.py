class Solution:
    def knightDialer(self, n: int) -> int:
        if n == 1:
            return 10

        mod = 10 ** 9 + 7

        grid = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9],
            [-1, 0, -1]
        ]

        rows = len(grid)
        cols = len(grid[0])

        kdirections = [
            [2, 1], [2, -1], [-2, 1], [-2, -1],
            [-1, 2], [1, 2], [-1, -2], [1, -2]
        ]

        dp = [[[0] * (n + 1) for _ in range(cols)] for _ in range(rows)]

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != -1:
                    dp[r][c][n] = 1

        for steps in range(n - 1, 0, -1):
            for r in range(rows):
                for c in range(cols):
                    if grid[r][c] == -1:
                        continue

                    for dr, dc in kdirections:
                        nr = r + dr
                        nc = c + dc

                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != -1:
                            dp[r][c][steps] += dp[nr][nc][steps + 1]

                    dp[r][c][steps] %= mod

        res = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != -1:
                    res += dp[r][c][1]

        return res % mod
        # edge case 
        if n == 1:
            return 10 

        mod = 10 ** 9 + 7 
        grid = [[1 , 2 , 3]
                ,[4 , 5 , 6]
                ,[7 , 8 , 9]
                ,[-1 , 0 , -1]]

        rows = len(grid)
        cols = len(grid[0])
        kdirections = [[2 , 1] , [2 , -1] ,[-2 , 1] , [-2 , -1] ,[- 1 , 2] , [1 , 2] , [-1 , -2] , [1 , -2]]

        
        @cache 
        def dfs( r , c , steps):

            # out of bounds condition 
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == -1:
                return 0 
            
            if steps == n:
                return 1

            ans = 0 

            for dr , dc in kdirections:
                kdr = dr + r
                kdc = dc + c

                ans += dfs(kdr , kdc , steps + 1)
            
            return ans % mod
            
            
        res = 0 
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != -1:
                    res = (res + dfs(r , c , 1)) % mod # steps
        
        return res % mod



        