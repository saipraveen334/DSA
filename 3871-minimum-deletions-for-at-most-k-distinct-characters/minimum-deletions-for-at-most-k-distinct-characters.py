class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # minheap and hashmap 

        # edge case 
        if k >= len(set(s)):
            return 0

        hashMap = {}

        for c in s:
            hashMap[c] = 1 + hashMap.get(c , 0)
        
        minheap = list(hashMap.values())
        heapq.heapify(minheap)

        n = len(set(s)) - k 
        res = 0

        while n > 0:
            res += heapq.heappop(minheap)
            n -= 1
            
        return res
        

        # hashmap and sorting 
        dSet = set()
        hashMap = {}

        for c in s:
            hashMap[c] = 1 + hashMap.get(c , 0)
            dSet.add(c)
        
        # edge case 
        if k >= len(dSet):
            return 0

        n = len(dSet) - k 
        res = 0 

        for key in sorted(hashMap , key = hashMap.get):
            if n == 0:
                break

            res += hashMap[key]
            n -= 1

        return res