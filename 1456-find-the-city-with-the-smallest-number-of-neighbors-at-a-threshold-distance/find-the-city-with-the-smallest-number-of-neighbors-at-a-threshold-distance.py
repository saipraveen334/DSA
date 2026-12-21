class Solution:
    def findTheCity(self, n: int, edges: list[list[int]], distanceThreshold: int) -> int:
        adj = defaultdict(list)

        for u , v , dist in edges:
            adj[u].append((v , dist))
            adj[v].append((u , dist))
        
        def dijstra(src):
            minheap = [(0 ,src)]
            visit = set()

            while minheap:
                dist , node = heapq.heappop(minheap)

                if node in visit:
                    continue 
                
                visit.add(node)

                for nei , dist2 in adj[node]:
                    neiDist = dist2 + dist 

                    if neiDist <= distanceThreshold:
                        heapq.heappush(minheap , (neiDist , nei))

            return len(visit) - 1

        
        minCount = n 
        res = -1

        for src in range(n):
            count = dijstra(src)

            if count <= minCount:
                minCount = count
                res = src
        return res        