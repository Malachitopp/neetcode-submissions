# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        merged = None

        q = deque(lists ) 
        while len(q) > 1 :
            list1 = q.popleft() 
            list2 = q.popleft() 
            together = self.merge2Lists(list1, list2) 
            q.append(together)


        return q[0] if q else None
    



    def merge2Lists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode() 
        cur = dummy 
        while list1 and list2:
            if list1.val <= list2.val:
                cur.next = list1 
                list1 = list1.next 
            elif list1.val > list2.val:
                cur.next = list2
                list2 = list2.next 
            
            cur = cur.next 
        
        if list1:
            cur.next = list1 
        if list2:
            cur.next = list2 
        
        return dummy.next 

