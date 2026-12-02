class UnionFind:
    def __init__(self , n):
        self.par = [i for i in range(n)]
        self.rank = [0] * (n)
    
    def Find(self , x):
        while x != self.par[x]:
            x = self.par[x]
            self.par[x] = self.par[self.par[x]]
        return x
    
    def Union(self , x , y):
        p1 = self.Find(x)
        p2 = self.Find(y)

        if p1 == p2:
            return 
        
        if self.rank[p1] < self.rank[p2]:
            self.par[p1] = p2
            self.rank[p2] += self.rank[p1]

        else:
            self.par[p2] = p1
            self.rank[p1] += self.rank[p2]
                 
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        uf = UnionFind(n)

        for a , b in pairs:
            uf.Union(a , b)

        groups = {}

        for i in range(n):
            root = uf.Find(i)
            groups.setdefault(root , []).append(i)
        
        res = list(s)

        for idx in groups.values():
            chars = sorted(s[i] for i in idx)

            for i , ch in zip(idx , chars):
                res[i] = ch 
        
        return "".join(res)






        

        