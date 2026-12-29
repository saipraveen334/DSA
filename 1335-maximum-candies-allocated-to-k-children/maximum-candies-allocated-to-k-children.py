class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        total = sum(candies)
        # edge case 
        if total < k:
            return 0

        def getK(num):
            child = 0 
            for c in candies:
                child += (c // num)
            
            return child

        l = 1
        r = total // k 

        while l <= r:
            candy = l + (r - l) // 2

            if getK(candy) >= k:
                res = candy 
                l = candy + 1
            else:
                r = candy - 1
        return res

        
        