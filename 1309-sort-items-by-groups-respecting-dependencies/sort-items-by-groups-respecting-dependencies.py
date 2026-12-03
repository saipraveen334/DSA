class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        # -1 is not group they must be unique only topo on 0,1...n. 
        for i in range(n):
            if group[i] == -1:
                group[i] = m 
                m += 1
        
        # build  item graph and gropu graph 
        item_graph = defaultdict(list)
        item_indegree = [0] * (n)

        group_graph = defaultdict(list)
        group_indegree = [0] * m 


        for cur in range(n):

            for prev in beforeItems[cur]:

                item_graph[prev].append(cur)
                item_indegree[cur] += 1

                if group[prev] != group[cur]:
                    group_graph[group[prev]].append(group[cur])
                    group_indegree[group[cur]] += 1
        
        # topological sort 

        def topo(graph , indegree , size):
            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)
            
            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)
            
            return order if len(order) == size else []
        
        # get item and graphs groups order 
        item_order = topo(item_graph , item_indegree , n)
        group_order = topo(group_graph , group_indegree , m)

        groups = defaultdict(list)
        res =[]

        for item in item_order:
            groups[group[item]].append(item)
        
        for g in group_order:
            res.extend(groups[g])
        
        return res

        



            


