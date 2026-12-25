class Solution:
    def validPartition(self, nums: list[int]) -> bool:
        n = len(nums)
        if n == 2:
            return nums[0] == nums[1]
        
        memo = {}

        def dfs(i):
            # base case 
            if i == n:
                return True 
            
            # edge case 
            if i > n:
                return 
            
            if i in memo:
                return memo[i]
            
            # condition 1 
            if i + 1 < n and nums[i] == nums[i + 1]:
                if dfs(i + 2):
                    memo[i] = True 
                    return True 
            
            # condition 2 and 3 
            if i + 2 < n:
                con2 = nums[i] == nums[i + 1] == nums[i + 2]
                con3 = (nums[i + 2] - nums[i + 1] == 1) and (nums[i + 1] - nums[i] == 1)

                if con2 or con3:
                    if dfs(i + 3):
                        memo[i] = True 
                        return True 
                        
                memo[i] = False
                return False
        
        return dfs(0)
            

        