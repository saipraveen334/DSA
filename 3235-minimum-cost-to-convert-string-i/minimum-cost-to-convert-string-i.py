class Solution:
    def minimumCost(self, source: str, target: str, original: List[str], changed: List[str], cost: List[int]) -> int:

        adj = defaultdict(list)
        for u , v , cst in zip(original , changed , cost):
            adj[u].append((v ,cst))
        
        def dijkstra(src):
            minheap = [(0 , src)]
            minCost_map = {}

            while minheap:
                cost , node = heapq.heappop(minheap)

                if node in minCost_map:
                    continue
                
                minCost_map[node] = cost

                for nei , neiCost in adj[node]:
                    heapq.heappush(minheap , (neiCost + cost , nei))

            return minCost_map
        
        # collect the state with possible reachable states with min_cost 
        minCost_maps = {c : dijkstra(c) for c in set(source)}
        res = 0

        for src , dst in zip(source , target):
            if dst not in minCost_maps[src]:
                return -1
            res += minCost_maps[src][dst]

        return res




        