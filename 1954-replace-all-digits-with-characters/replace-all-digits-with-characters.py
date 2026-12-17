class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)

        for i in range(1 , len(s) , 2):
            val = ord(s[i -1])
            shift = int(s[i])

            s[i] = chr(val + shift)

        return "".join(s)
        