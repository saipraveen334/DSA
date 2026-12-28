class Solution:
    def firstUniqChar(self, s: str) -> int:
        hashMap = {}
        
        for c in s:
            hashMap[c] = 1 + hashMap.get(c , 0)
        
        for i , c in enumerate(s):
            if hashMap[c] == 1:
                return i 
        return -1