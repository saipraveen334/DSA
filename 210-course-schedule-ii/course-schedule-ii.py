class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        res = []
        adj = defaultdict(list)
        indegree = [0] * numCourses 

        for src , dst in prerequisites:
            adj[src].append(dst)
            indegree[dst] += 1
        
        q = deque()
        finish = 0 

        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        
        while q:
            node = q.popleft()
            res.append(node)
            finish += 1

            for nei in adj[node]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)

        return res[::-1] if finish == numCourses else []

        