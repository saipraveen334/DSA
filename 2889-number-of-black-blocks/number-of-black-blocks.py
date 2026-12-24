class Solution:
    def countBlackBlocks(self, m: int, n: int, coordinates: List[List[int]]) -> List[int]:
        # optimal 
        mp = defaultdict(int)

        for x , y in coordinates:
            for i in range (max(0 , x - 1) , min(m - 2, x) + 1):
                for j in range(max(0 , y - 1) , min(n - 2, y) + 1):
                    mp[(i , j)] += 1

        res = [0] * 5
        for val in mp.values():
            res[val] += 1
        
        res[0] = ((m - 1) * (n - 1)) - len(mp)

        return res


        # brute force 
        grid = [[1] * n for _ in range(m)]

        # mark the black block
        for x , y in coordinates:
            grid[x][y] = -1 

        res = [0] * 5
        directions = [[0 , 0],[0 , 1] , [1 , 0] , [1 , 1]]

        def getCount(r , c):
            idx = 0
            for dr , dc in directions:
                nr = dr + r
                nc = dc + c

                idx += 1 if grid[nr][nc] == -1 else 0
            
            res[idx] += 1

        for r in range(m - 1):
            for c in range(n - 1):
                getCount(r , c)
        return res
        