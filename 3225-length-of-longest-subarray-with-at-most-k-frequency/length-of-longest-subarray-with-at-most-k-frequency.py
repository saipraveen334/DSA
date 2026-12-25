class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        hashMap = defaultdict(int)
        l = 0
        res = 0

        for r in range(len(nums)):
            hashMap[nums[r]] += 1

            while hashMap[nums[r]] > k:
                hashMap[nums[l]] -= 1
                l += 1
                
            # calculate window size
            res = max(res , r - l + 1)
        return res



