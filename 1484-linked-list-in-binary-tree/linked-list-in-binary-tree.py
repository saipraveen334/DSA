class Solution:
    def isSubPath(self, head: ListNode | None, root: TreeNode | None) -> bool:
        # edge case 
        if not head:
            return True

        # dfs for the linked list check 
        def dfs(node , cur):
            # base case 
            if cur is None:
                return True 
            
            if node is None or node.val != cur.val:
                return False
            
            
            return dfs(node.left , cur.next) or dfs(node.right , cur.next)

            
        # bfs for traversing 
        def bfs(node):
            q = deque()
            q.append(node)

            while q:
                n = len(q)

                for _ in range(n):
                    node = q.popleft()

                    if node.val == head.val:
                        if dfs(node , head):
                            return True 

                    if node.left:
                        q.append(node.left)
                    
                    if node.right:
                        q.append(node.right)
            return False 
        return bfs(root)
    




        if not head:
            return True

        # BFS to search for the linked list
        def bfs(node):
            q = deque([(head, node)])

            while q:
                temp, cur = q.popleft()

                if temp is None:
                    return True

                if cur is None or cur.val != temp.val:
                    continue

                q.append((temp.next, cur.left))
                q.append((temp.next, cur.right))

            return False

        # DFS to traverse the tree
        def dfs(node):
            if not node:
                return False

            if node.val == head.val:
                if bfs(node):
                    return True

            if dfs(node.left):
                return True

            if dfs(node.right):
                return True

            return False

        return dfs(root)