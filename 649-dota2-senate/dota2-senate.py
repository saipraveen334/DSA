class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        senate = list(senate)
        D = deque()
        R = deque()
        n = len(senate)

        for i , ch in enumerate(senate):
            if ch == "R":
                D.append(i)
            else:
                R.append(i)
        
        while D and R:
            rTurn = R.popleft()
            dTurn = D.popleft()

            if rTurn < dTurn:
                R.append(rTurn + n)
            else:
                D.append(dTurn + n)
        
        return "Radiant" if D else "Dire"
        