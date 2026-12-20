class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def calculateMax():
            left = [0] * n
            right = [0] * n
            stack = []

            for i in range(n):
                while stack and nums[stack[-1]] <= nums[i]:
                    stack.pop()

                left[i] = i - stack[-1] if stack else i + 1
                stack.append(i)

            stack = []

            for i in range(n - 1, -1, -1):
                while stack and nums[stack[-1]] < nums[i]:
                    stack.pop()

                right[i] = stack[-1] - i if stack else n - i
                stack.append(i)

            return sum(nums[i] * left[i] * right[i] for i in range(n))

        def calculateMin():
            left = [0] * n
            right = [0] * n
            stack = []

            for i in range(n):
                while stack and nums[stack[-1]] >= nums[i]:
                    stack.pop()

                left[i] = i - stack[-1] if stack else i + 1
                stack.append(i)

            stack = []

            for i in range(n - 1, -1, -1):
                while stack and nums[stack[-1]] > nums[i]:
                    stack.pop()

                right[i] = stack[-1] - i if stack else n - i
                stack.append(i)

            return sum(nums[i] * left[i] * right[i] for i in range(n))

        return calculateMax() - calculateMin()

        res = 0 

        for i in range(len(nums)):

            maxi = float("-inf")
            mini = float("inf")

            for j in range(i , len(nums)):
                maxi = max(maxi , nums[j])
                mini = min(mini , nums[j])

                res += (maxi - mini)
        return res
        