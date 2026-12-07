class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for i in range(len(s)):

            if stack:
                ch = stack[-1]
                val = abs(ord(s[i]) - ord(ch))

                if val == 1 or (val == 25 and (s[i] == 'z' or s[i] == 'a')):
                    stack.pop()
                
                else:
                    stack.append(s[i])
            
            else:
                stack.append(s[i])
        
        return "".join(stack)


        