class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        q = deque([0])
        far = 0 

        while q:
            i = q.popleft()
            start = max(i + minJump , far + 1)

            for j in range(start , min(len(s) , maxJump + i + 1)):
                if s[j] == "0":
                    q.append(j)

                    if j == len(s) - 1:
                        return True 

            far = i + maxJump

        return False

        n = len(s)
        memo = {}

        def dfs(i):
            if i == n - 1 and s[i] == '0':
                return True 
            
            if i in memo:
                return memo[i]
            
            for j in range(i + minJump , min(i + maxJump + 1 , n )):
                if s[j] == '0':
                    if dfs(j):
                        memo[i] = True 
                        return True
                        break

            memo[i] = False 
            return False 

        return dfs(0)

        