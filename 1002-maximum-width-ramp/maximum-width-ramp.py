class Solution:
    def maxWidthRamp(self, nums: list[int]) -> int:
        n = len(nums)
        maxRight = [0] * n
        mx = float("-inf")
        for i in range(n - 1 , -1 , -1):
            if nums[i] > mx:
                mx = nums[i]
            maxRight[i] = mx
        
        # sliding window 
        l = 0
        res = 0

        for r in range(n):

            while maxRight[r] < nums[l]:
                l += 1
            
            # calculate window size
            res = max(res , r - l)
        return res


        # brute force sol 
        res = 0
        for i in range(len(nums)):
            for j in range(i + 1 , len(nums)):

                if nums[j] >= nums[i]:
                    res = max(res , j - i)
        return res

        