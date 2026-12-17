class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = sorted(nums , key = abs , reverse = True)[:3]
        pro = 1 
        res[2] = 10 ** 5

        for val in res:
            pro *= abs(val)
            
        return pro
