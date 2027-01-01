class Solution:
    def maxUncrossedLines(self, nums1: list[int], nums2: list[int]) -> int:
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