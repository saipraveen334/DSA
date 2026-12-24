class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        # monotonic stack 
        mod = 10 ** 9 + 7
        n = len(arr)
        res = 0 
        stack = [] # idx , count 
        left = [0] * n 
        right = [0] * n 

        # build the left array 
        for i in range(n):
            count = 1 

            while stack and arr[stack[-1][0]] > arr[i]:
                idx , cnt = stack.pop()
                count += cnt
            
            left[i] = count
            stack.append((i , count))

        stack = []
        # build the right array 
        for i in range(n - 1 , -1 , -1):
            count = 1

            while stack and arr[stack[-1][0]] >= arr[i]:
                idx , cnt = stack.pop()
                count += cnt
            
            right[i] = count
            stack.append((i , count))
        
        for i in range(n):
            res += (left[i] * right[i] * arr[i]) % mod
        
        return res % mod

        # brute force 
        res = 0
        for i in range(len(arr)):

            mn = float("inf")

            for j in range(i , len(arr)):
                mn = min(mn , arr[j])

                res += mn 
        return res
        