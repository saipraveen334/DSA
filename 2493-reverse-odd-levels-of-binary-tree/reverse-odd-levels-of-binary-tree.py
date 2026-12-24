# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def reverseOddLevels(self, root: TreeNode | None) -> TreeNode | None:
        # bfs 
        q = deque([root])
        level = 1

        while q:
            nodes = []
            for _ in range(len(q)):
                node = q.popleft()
                nodes.append(node)

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            level += 1
            
            if level % 2:
                l = 0 
                r = len(nodes) - 1

                while l < r:
                    nodes[l].val , nodes[r].val = nodes[r].val , nodes[l].val

                    l += 1
                    r -= 1
        return root 


        # dfs 
        def dfs(left , right , level):
            if not left or not right:
                return 
            
            if level % 2:
                left.val , right.val = right.val , left.val
            
            dfs(left.left , right.right , level + 1)
            dfs(left.right , right.left , level + 1)

        dfs(root.left , root.right , 1)
        return root
        