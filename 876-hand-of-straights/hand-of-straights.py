class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False 

        hashMap = {}

        for n in hand:
            hashMap[n] = 1 + hashMap.get(n , 0)
        
        minheap = list(hashMap.keys())
        heapq.heapify(minheap)

        while minheap:
            val = minheap[0]

            for num in range(val , val + groupSize):
                if num not in hashMap:
                    return False 
                
                hashMap[num] -= 1

                if hashMap[num] == 0:
                    if num != minheap[0]:
                        return False
                    heapq.heappop(minheap)
        return True

                
