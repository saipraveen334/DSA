class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mapNum = {}

        for i , n in enumerate(nums):
            mapNum[n] = i 
        
        for a , b in operations:
            idx = mapNum[a]
            nums[idx] = b 

            del mapNum[a]
            mapNum[b] = idx 
            
        return nums
        