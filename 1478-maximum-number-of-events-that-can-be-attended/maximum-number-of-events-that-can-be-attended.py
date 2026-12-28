class Solution:
    def maxEvents(self, events: list[list[int]]) -> int:
        events.sort()
        minheap = []
        i = 0 
        res = 0 
        day = 0 
        n = len(events)

        while i < n or minheap:
            if not minheap:
                day = max(day , events[i][0])
            
            # add the events of the cur day 
            while i < n and day >= events[i][0]:
                heapq.heappush(minheap , events[i][1])
                i += 1

            # remove the events of the before cur day 
            while minheap and minheap[0] < day:
                heapq.heappop(minheap)
            

            if minheap:
                heapq.heappop(minheap)
                res += 1
                day += 1

        return res


            
        