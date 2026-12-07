class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        inDegree = defaultdict(int)
        outDegree = defaultdict(int)

        for u , v in pairs:
            adj[u].append(v)
            inDegree[v] += 1
            outDegree[u] += 1
        
        start = pairs[0][0]
        
        # node having the out 1 and in 0 is actually a starting node 
        for node in outDegree:
            if outDegree[node] - inDegree[node] == 1:
                start = node 
                break 
        
        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if adj[node]:
                nei = adj[node].pop()
                stack.append(nei)
            else:
                path.append(stack.pop())
        
        path.reverse()

        res = []
        n = len(path)

        for i in range(n - 1):
            res.append([path[i] , path[i + 1]])
        
        return res


        

        