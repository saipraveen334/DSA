class UnionFind:
    def __init__(self , n):
        self.par = [i for i in range(n)]
        self.rank = [1] * (n + 1)
    
    def find(self , x):
        while x != self.par[x]:
            self.par[x] = self.par[self.par[x]]
            x = self.par[x]
        return x
    
    def union(self , x , y):
        p1 = self.find(x)
        p2 = self.find(y)

        if p1 == p2:
            return 

        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
            self.rank[p1] += self.rank[p2] 

        else:
            self.par[p1] = p2 
            self.rank[p2] += self.rank[p1]
        
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        uf = UnionFind(n)
        res = [] # boolean list 

        for u , v in requests:
            pu = uf.find(u)
            pv = uf.find(v)

            if pu == pv:
                res.append(True)
                continue 
            
            valid = True # set valid to True initially 

            for a , b in restrictions:
                pa = uf.find(a)
                pb = uf.find(b)

                if (pa == pu and pb == pv) or (pb == pu and pa == pv):
                    valid = False 
                    break 
            
            if valid:
                uf.union(u , v)
            
            res.append(valid)
        
        return res


                
        