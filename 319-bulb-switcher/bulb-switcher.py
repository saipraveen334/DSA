class Solution:
    def bulbSwitch(self, n: int) -> int:
        return ceil(sqrt(n + 1)) - 1
        
        # brute force 
        bulbs = [1] * (n) 
        i = 2

        while i <= n:
            quo = n // i 
            j = 1

            while quo:
                bulbs[(i * j) - 1] *= -1
                quo -= 1 
                j += 1
            i += 1

        res = 0 
        for n in bulbs:
            if n == 1:
                res += 1
        return res