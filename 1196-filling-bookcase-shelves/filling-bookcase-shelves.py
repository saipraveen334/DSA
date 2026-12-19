class Solution:
    def minHeightShelves(self, books: list[list[int]], shelfWidth: int) -> int:
        # recursive + memo 
        memo = {}

        def helper(i):
            if i == len(books):
                return 0 
            
            if i in memo:
                return memo[i]
            
            maxH = 0 
            memo[i] = float("inf")
            curWidth = shelfWidth 

            for j in range(i , len(books)):
                w , h = books[j]

                if curWidth < w:
                    break 
                
                curWidth = curWidth - w 
                maxH = max(maxH , h)

                memo[i] = min(memo[i] , helper(j + 1) + maxH)
            
            return memo[i]

        return helper(0)

        # brute force recursion 
        res = float("inf")

        @cache 
        def dfs(i , thick , height , total):

            nonlocal res 
            if i == len(books):
                res = min(res , total + height)
                return res 

            t = books[i][0]
            h = books[i][1]

            if thick + t <= shelfWidth:
                dfs(i + 1 , thick + t , max(h , height) , total)

            dfs( i + 1 , t , h , total + height)

        dfs(0 , 0 , 0 , 0) # book , thickness , height 

        return res