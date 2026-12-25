class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        # space optimised sol 
        n = len(isConnected)
        visit = set()

        def dfs(node):
            visit.add(node)

            for nei in range(n):
                if nei not in visit and isConnected[node][nei] == 1:
                    dfs(nei)

        res = 0 
        for node in range(n):
            if node not in visit:
                dfs(node)
                res += 1

        return res





        n = len(isConnected)
        adj = defaultdict(list)

        for i in range(n):
            for j in range(n):
                if isConnected[i][j] == 1:
                    adj[i].append(j)
                    adj[j].append(i)
        
        visit = set()

        def dfs(node):
            visit.add(node)

            for nei in adj[node]:
                if nei in visit:
                    continue 
                dfs(nei)

        res = 0
        for node in range(n):
            if node not in visit:
                dfs(node)
                res += 1

        return res
        


        