class Solution:
    def maxUncrossedLines(self, nums1: list[int], nums2: list[int]) -> int:
        # tabulation 
        dp = [[0] * (len(nums2) + 1) for _ in range(len(nums1) + 1)]
        rows = len(nums1)
        cols = len(nums2)

        for i in range(len(nums1) - 1 , -1 , -1):
            for j in range(len(nums2) - 1 , -1 , -1):
                if nums1[i] == nums2[j]:
                        dp[i][j] = 1 + dp[i + 1][j + 1]
                else:
                    r = dp[i + 1][j]  
                    d = dp[i][j + 1] 
                    dp[i][j] = max(r , d)
        return dp[0][0] 




        # brute force + memoization 
        memo = {}
        res = 0 

        def dfs(i , j):
            if i == len(nums1) or j == len(nums2):
                return 0 
            
            if (i , j) in memo:
                return memo[(i , j)]
            
            if nums1[i] == nums2[j]:
                memo[(i , j)] = 1 + dfs(i + 1 , j + 1)
            
            else:
                memo[(i , j)] = max(dfs(i + 1 , j) , dfs(i , j + 1))
            
            return memo[(i , j)]

        return dfs(0 , 0)
        # brute force backtracking 
        def dfs(i , j):
            if i == len(nums1) or j == len(nums2):
                return 0 
            
            if nums1[i] == nums2[j]:
                return 1 + dfs(i + 1 , j + 1)
            
            return max(dfs(i + 1 , j) , dfs(i , j + 1))

        return dfs(0 , 0)