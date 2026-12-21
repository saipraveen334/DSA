class Solution:
    def robotSim(self, commands: list[int], obstacles: list[list[int]]) -> int:
        x , y = 0 , 0 
        res = 0
        # n , e , s , w
        directions = [[0 , 1] , [1 , 0] , [0 , -1] , [-1 , 0]] 
        obstacles = {tuple(o) for o in obstacles}

        d = 0   #intially the direction is north 

        for c in commands:
            if c == -1:
                d = (d + 1) % 4 

            elif c == -2:
                d = (d + 3) % 4

            else:
                dx , dy = directions[d]

                for _ in range(c):
                    if (x + dx , y + dy) in obstacles:
                        break 
                    
                    x = x + dx 
                    y = y + dy 
                
                res = max(res , x ** 2 + y ** 2)
        return res

            
        