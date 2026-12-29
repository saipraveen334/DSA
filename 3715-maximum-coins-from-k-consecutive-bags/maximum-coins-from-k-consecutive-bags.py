class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        # segments are non overlapping so we use prefix sum bs sliding window 
        coins.sort()
        st = []
        prefix = [0]
        n = len(coins)

        for l , r , c in coins:
            st.append(l)
            # the sum of coins form l to r 
            prefix.append(prefix[-1] + (r - l + 1) * c) 
        
        def getSum(x):
            idx = bisect_right(st , x) - 1

            if idx < 0:
                return 0 
            
            l , r , c = coins[idx]

            return prefix[idx] + (min(x , r) - l + 1) * c
        
        # best window
        res = 0 

        for l , r , c in coins:
            # starts with l
            left = getSum(l - 1)
            right = getSum(l + k - 1)

            res = max(res , right - left)

            # ends with r
            left = getSum(r - k)
            right = getSum(r)

            res = max(res , right - left)

        return res



        