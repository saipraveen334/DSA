class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hashMap = {}

        for b in bulbs:
            hashMap[b] = 1 + hashMap.get(b , 0)

            if hashMap[b] == 2:
                hashMap[b] = 0 
                del hashMap[b]
        
        res = []
        for key ,values in hashMap.items():
            res.append(key)
            
        return sorted(res)
        