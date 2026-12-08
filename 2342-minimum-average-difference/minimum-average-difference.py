class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums) 

        leftPre = [0] * n
        rightPre = [0] * n

        leftPre[0] = nums[0]
        rightPre[-1] = nums[-1]

        for i in range(1 , n):
            leftPre[i] = leftPre[i - 1] + nums[i]
        
        for j in range(n - 2 , -1 , -1):
            rightPre[j] = rightPre[j + 1] + nums[j]
        
        # cal the min 
        res = float("inf")
        ans = 0

        for i in range(n):
            left = leftPre[i] // (i + 1)
            right = 0 if i == n -1 else rightPre[i + 1] // (n - (i + 1))

            val = abs(left - right)

            if val < res:
                res = val
                ans = i 
                # optimized code
                if res == 0:
                    break 
        return ans 
            

        