# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        rightSweeper: Optional[ListNode] = head 
        # move it k nodes to the right. Now from the start to rightSweeper is a list that you can reverse 
        copyK = k
        while k > 1 and rightSweeper:
            rightSweeper = rightSweeper.next 
            k -= 1
        if not rightSweeper:
            return  head 

        storedPosition = rightSweeper.next 

        

        rightSweeper.next = None 

        temp = self.reverseLinkedList(head)

        head.next = self.reverseKGroup(storedPosition, copyK)

        return temp 
        

    def reverseLinkedList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        cur = head 
        prev = None 
        while cur:
            nxt = cur.next 
            cur.next = prev
            prev = cur 
            cur = nxt 
        
        return prev 