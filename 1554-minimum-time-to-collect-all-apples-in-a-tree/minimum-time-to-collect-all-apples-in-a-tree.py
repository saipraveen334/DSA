class Solution:
    def minTime(self, n: int, edges: list[list[int]], hasApple: list[bool]) -> int:
        # topological sort  , pruning back to top 
        adj = defaultdict(list)
        indegree = [0] * (n)

        for u , v in edges:
            adj[u].append(v)
            adj[v].append(u)
            indegree[u] += 1
            indegree[v] += 1
        
        q = deque()

        for i in range(1 , n):
            if indegree[i] == 1:
                q.append(i)
                indegree[i] == 0  # adding the leafs 
        
        time = [0] * n 

        while q:
            node = q.popleft()
            

            for nei in adj[node]:
                if indegree[nei] <= 0:
                    continue 

                indegree[nei] -= 1

                if hasApple[node] or time[node] > 0:
                    time[nei] += time[node] + 2

                # making the nodes as leafs with indegree 1 and adding them into queue 
                if indegree[nei] == 1 and nei != 0:
                    q.append(nei)

        return time[0]
                
            
        
        
        