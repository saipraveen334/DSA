class Solution:
    def shortestBridge(self, grid: list[list[int]]) -> int:
        # dfs + bfs 

        # dfs 
        rows = len(grid)
        cols = len(grid[0])
        visit = set()
        directions = [[0 , 1] , [1 , 0] , [-1 , 0] , [0 , -1]]

        def dfs(r , c):

            # out of bounds 
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == 0 or ( r, c) in visit:
                return 
            
            visit.add((r , c))

            for dr , dc in directions:
                nr = dr + r
                nc = dc + c

                dfs(nr , nc)
        
        # now use visit set and bfs for finding other island 
        # bfs 

        def bfs():
            res = 0 
            q = deque(visit)

            while q:
                for _ in range(len(q)):
                    r , c = q.popleft()

                    for dr , dc in directions:
                        nr = dr + r
                        nc = dc + c

                        # out of bounds 
                        if nr < 0 or nc < 0 or nr >= rows or nc >= cols or (nr , nc) in visit:
                            continue 
                        
                        if grid[nr][nc]:
                            return res
                        
                        
                        q.append((nr , nc))
                        visit.add((nr ,nc))
                    
                res += 1
            return res
        

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]:
                    dfs(r , c)
                    return bfs()



