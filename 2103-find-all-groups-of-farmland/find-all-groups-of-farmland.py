class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        visit = set()
        rows = len(land)
        cols = len(land[0])
        res = []
        directions = [[0 , 1] , [1 , 0] , [0 , -1] , [-1 , 0]]

        def dfs(r ,  c , btCorner):

            # out of bounds 
            if r < 0 or c < 0 or c >= cols or r >= rows or land[r][c] == 0:
                return 

            visit.add((r , c))

            btCorner[0] = max(btCorner[0] , r)
            btCorner[1] = max(btCorner[1] , c)

            for dr , dc in directions:
                nr = dr + r
                nc = dc + c 

                if (nr , nc) not in visit:
                    dfs(nr , nc , btCorner)
            
            return 
            
        for r in range(rows):
            for c in range(cols):
                if (r , c) not in visit and land[r][c] == 1:
                    btCorner = [r , c]
                    dfs(r ,c , btCorner)

                    res.append([r , c , btCorner[0] , btCorner[1]])
        
        return res


