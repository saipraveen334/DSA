class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        countF = 0
        hamsters = list(hamsters)
        n = len(hamsters)

        for i in range(n):
            if hamsters[i] == 'H':

                if i > 0 and hamsters[i - 1] == 'F':
                    continue

                if i + 1 < n and hamsters[i + 1] == '.':
                    hamsters[i + 1] = 'F'
                    countF += 1

                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters[i - 1] = 'F'
                    countF += 1

                else:
                    return -1

        return countF