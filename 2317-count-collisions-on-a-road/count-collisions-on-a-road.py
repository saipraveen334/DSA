class Solution:
    def countCollisions(self, directions: str) -> int:
        directions = list(directions)
        stack = []
        res = 0

        for c in directions:
            if c == "L":
                if stack and stack[-1] == "R":
                    res += 2
                    stack.pop()

                    while stack and stack[-1] == "R":
                        res += 1
                        stack.pop()

                    stack.append("S")

                elif stack and stack[-1] == "S":
                    res += 1

            elif c == "S":
                while stack and stack[-1] == "R":
                    res += 1
                    stack.pop()

                stack.append("S")

            else:
                stack.append("R")

        return res