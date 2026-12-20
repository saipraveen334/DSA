class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:

        res = 0 

        for i in range(len(nums)):

            maxi = float("-inf")
            mini = float("inf")

            for j in range(i , len(nums)):
                maxi = max(maxi , nums[j])
                mini = min(mini , nums[j])

                res += (maxi - mini)
        return res
        