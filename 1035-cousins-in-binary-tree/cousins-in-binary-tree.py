# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCousins(self, root: TreeNode | None, x: int, y: int) -> bool:

        def bfs(value):
            q = deque([root])
            level = 0

            while q:
                for _ in range(len(q)):
                    node = q.popleft()
                    
                    # return False if they are siblings
                    if node.left and node.right:
                        if (node.left.val == x and node.right.val == y) or (node.left.val == y and node.right.val == x):
                            return -1

                    if node.val == value:
                        return level 

                    if node.left:
                        q.append(node.left)

                    if node.right:
                        q.append(node.right)
                level += 1
        
        l1 = bfs(x)
        l2 = bfs(y)
            
        return False if l1 == -1 else l1 == l2 




        