class Solution:
    def minimumSize(self, nums: list[int], maxOperations: int) -> int:
        # divide func
        def can_divide(num):
            ops = 0
            for n in nums:
                ops += ceil(n / num) - 1

                if ops > maxOperations:
                    return False
            return True

        # binary search 
        l = 1
        r = max(nums)

        while l < r:
            m = l + ((r - l) // 2)

            if can_divide(m):
                r = m 
            else:
                l = m + 1
    
        return l



        