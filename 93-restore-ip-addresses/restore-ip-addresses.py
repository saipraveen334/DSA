class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        res = []
        # edge case 
        if len(s) > 12:
            return res 

        def dfs(i , dots , curIp):
            # base case
            if i == len(s) and dots == 4:
                res.append(curIp[:-1])
                return 
            
            # edge case
            if dots > 4 :
                return 
            
            for j in range(i , min(i + 3 , len(s))):
                # preceeding zeros
                if i != j and s[i] == '0':
                    continue
                
                if int(s[i: j + 1]) <= 255:
                    dfs(j + 1 , dots + 1 , curIp + s[i : j + 1] + '.')

        dfs(0 , 0 , "")
        return res