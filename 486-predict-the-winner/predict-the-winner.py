class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        total = sum(nums)

        @cache 
        def dfs(i, j, score, player1):
            if i > j:
                return score

            if player1:
                left = dfs(i + 1, j, score + nums[i], False)
                right = dfs(i, j - 1, score + nums[j], False)
                return max(left, right)

            else:
                left = dfs(i + 1, j, score, True)
                right = dfs(i, j - 1, score, True)
                return min(left, right)

        player1_score = dfs(0, len(nums) - 1, 0, True)

        return player1_score >= total - player1_score