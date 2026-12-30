class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hashMap = {}
        count = 1

        for s in arr:
            hashMap[s] = 1 + hashMap.get(s , 0)
        
        for s in arr:
            if hashMap[s] == 1:
                if count == k:
                    return s
                count += 1
        return ""
        

        