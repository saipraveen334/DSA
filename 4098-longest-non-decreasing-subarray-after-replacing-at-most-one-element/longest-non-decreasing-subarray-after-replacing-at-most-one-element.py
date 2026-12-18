class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1] * n 
        right = [1] * n 

        for i in range(1 , n):
            if nums[i] >= nums[i - 1]:
                left[i] = 1 + left[i - 1]
        
        for i in range(n - 2 , -1 , -1):
            if nums[i + 1] >= nums[i]:
                right[i] = 1 + right[i + 1]

        res = 1

        for i in range(n):
            l = 0 if (i - 1) < 0 else left[i - 1]
            r = 0 if (i + 1) > n - 1 else right[i + 1]

            res = max(res , l + 1 , r + 1)

            if 1 <= i <= n - 2 and nums[i - 1] <= nums[i + 1]:
                res = max(res , l + r + 1)
        return res

        