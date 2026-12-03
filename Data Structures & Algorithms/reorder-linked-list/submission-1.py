# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        slow, fast = head, head.next 
        while fast and fast.next:
            fast = fast.next.next 
            slow = slow.next 
        
        right = slow.next 

        # reverse right 
        slow.next = None
        prev = None
        while right:
            nxt = right.next
            right.next = prev 
            prev = right 
            right = nxt 
        second = prev

        first = head
        while second:
            temp1, temp2 = first.next, second.next  
            first.next = second
            second.next = temp1
            first, second = temp1, temp2
            
