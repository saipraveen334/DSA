# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:

        # reverse the linked list
        def reversed(head):
            prev = None 
            cur = head

            while cur:
                temp = cur.next
                cur.next = prev 
                prev = cur 
                cur = temp 

            return prev

        l1 = reversed(l1)
        l2 = reversed(l2)

        carry = 0 
        dummy = ListNode()
        cur = dummy

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0 
            val2 = l2.val if l2 else 0 

            val = val1 + val2 + carry 
            carry = val // 10 
            val = val % 10 

            cur.next = ListNode(val)

            # update the pointers
            l1 = l1.next if l1 else None 
            l2 = l2.next if l2 else None

            cur = cur.next 
            
        return reversed(dummy.next)
            






        