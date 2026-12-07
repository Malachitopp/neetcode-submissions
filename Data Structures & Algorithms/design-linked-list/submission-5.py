class ListNode:
    def __init__(self, val, next):
        self.val = val
        self.next = next 

class MyLinkedList:

    def __init__(self):
        self.head = ListNode(0, None) 
        self.size = 0 

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        cur = self.head
        while index > 0:
            cur = cur.next 
            index -= 1
        return cur.next.val 

    def addAtHead(self, val: int) -> None:
        node = ListNode(val, None)

        node.next = self.head.next # node points to where head was pointing 
        self.head.next = node # head now points at node which makes node the first element
        self.size += 1 


    def addAtTail(self, val: int) -> None:
        node = ListNode(val, None)
        cur = self.head 
        while cur.next:
            cur = cur.next 
        cur.next = node 
        self.size += 1 

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.size or index < 0:
            return

        cur = self.head 
        for _ in range(index):
            cur = cur.next 
        
        node = ListNode(val, None) 
        node.next = cur.next
        cur.next = node 
        self.size += 1 


    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        cur = self.head 
        for _ in range(index):
            cur = cur.next 
        cur.next = cur.next.next 
        self.size -= 1 


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)