class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        hashMap = {}
        l = 0 
        res = 0

        for r in range(len(fruits)):
            hashMap[fruits[r]] = 1 + hashMap.get(fruits[r], 0) 

            while hashMap and len(hashMap) > 2:
                hashMap[fruits[l]] -= 1

                if hashMap[fruits[l]] == 0:
                    del hashMap[fruits[l]]
                l += 1
            
            # calculate the window size
            res = max(res , r - l + 1)
        return res





        