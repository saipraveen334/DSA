class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1] * n 
        right = [1] * n 
        res = 0

        for i in range(1 , n):
            if i >= 2 and nums[i - 1] - nums[i] == nums[i - 2] - nums[i - 1]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
        
        for i in range(n - 2 , -1 , -1):
            if i + 2 < n and nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
        
        for i in range(n):
            l = 0 if (i - 1) == 0 else left[i - 1]
            r = 0 if (i + 1) == n else right[i + 1] 

            res = max(res , l + 1 , r + 1)

            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]

                if diff % 2 == 0:
                    d = diff // 2

                    if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                        l = left[i - 1]
                    else:
                        l = 1
                    
                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                        r = right[i + 1]
                    else:
                        r = 1

                    res = max(res , l + r + 1)
                    
        return min(res , n) 






        


