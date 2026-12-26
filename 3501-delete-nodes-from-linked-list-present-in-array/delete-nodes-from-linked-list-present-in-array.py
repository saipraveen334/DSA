# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        # delete optimized
        nums = set(nums)
        dummy = ListNode()
        dummy.next = head 
        prev = dummy 
        cur = head

        while cur:
            if cur.val in nums:
                cur = cur.next 
                prev.next = cur 
                continue 
            
            cur = cur.next 
            prev = prev.next 
            
        return dummy.next 

        # delete function # tle fck 
        def deleteNode(n , head):
            dummy = ListNode()
            dummy.next = head 
            prev = dummy 
            cur = head  

            while cur:
                if cur.val == n:
                    cur = cur.next
                    prev.next = cur 
                else:
                    # update the pointers
                    cur = cur.next
                    prev = prev.next 
            return dummy.next 


        for n in nums:
            head = deleteNode(n , head)
        return head

        