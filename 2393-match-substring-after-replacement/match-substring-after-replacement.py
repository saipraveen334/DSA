class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m = len(sub)
        # to compare the tuple pairs
        mapping = set(tuple(x) for x in mappings)

        for i in range(len(s) - m + 1):

            flag = True 

            for j in range(m):
                if s[i + j] != sub[j] and (sub[j] , s[i + j]) not in mapping:
                    flag = False 
                    break 
            
            if flag:
                return True 
        return False 

        