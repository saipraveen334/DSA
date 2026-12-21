class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        senate = list(senate)
        D = deque()
        R = deque()
        n = len(senate)

        for i , ch in enumerate(senate):
            if ch == "R":
                R.append(i)
            else:
                D.append(i)
        
        while D and R:
            rTurn = R.popleft()
            dTurn = D.popleft()

            if rTurn < dTurn:
                R.append(dTurn + n)
            else:
                D.append(rTurn + n)
        
        return "Radiant" if R else "Dire"
        