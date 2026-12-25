class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        # topological sort
        n = numCourses
        indegree = [0] * n 
        adj = defaultdict(list)

        for src ,  dst in prerequisites:
            adj[src].append(dst) 
            indegree[dst] += 1
        
        q = deque()
        finish = 0

        for i in range(n):
            if indegree[i] == 0:
                q.append(i)
           
        while q:
            node = q.popleft()
            finish += 1

            for nei in adj[node]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)

        return n == finish
