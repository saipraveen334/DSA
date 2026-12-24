class Solution:
    def maximumRemovals(self, s: str, p: str, removable: list[int]) -> int:
        def check(s , subS):
            l1 = 0 
            l2 = 0 

            while l1 < len(s) and l2 < len(subS):
                if l1 in removed or s[l1] != subS[l2]:
                    l1 += 1
                    continue
                
                l1 += 1
                l2 += 1

            return l2 == len(subS)

        l = 0
        res = 0
        r = len(removable) - 1

        while l <= r:
            m = (r + l) // 2

            removed = set(removable[:m + 1]) # non - inclusive 

            if check(s , p):
                res = max(res , m + 1)
                l = m + 1

            else:
                r = m - 1

        return res

         



        