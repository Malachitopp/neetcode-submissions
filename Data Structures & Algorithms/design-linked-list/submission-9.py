class Node:
    def __init__(self, val = 0 , next = None):
        self.val = val 
        self.next = next 

class MyLinkedList:

    def __init__(self):
        self.head = Node() 
        self.size = 0 

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        cur = self.head 
        while cur and index > 0:
            cur = cur.next 
            index -= 1 
        return cur.next.val 


    def addAtHead(self, val: int) -> None:
        temp = self.head.next 
        node = Node(val)
        self.head.next = node
        node.next = temp 
        self.size += 1 

    def addAtTail(self, val: int) -> None:
        cur = self.head 
        while cur.next:
            cur = cur.next 

        node = Node(val) 
        cur.next = node 
        node.next = None  
        self.size += 1   

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return
        cur = self.head 
        node = Node(val)
        while cur.next and index > 0:
            cur = cur.next 
            index -= 1 
        temp = cur.next 
        cur.next = node
        node.next = temp 
        self.size += 1 

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        cur = self.head 
        while cur.next and index > 0:
            cur = cur.next 
            index -= 1 
        
        cur.next = cur.next.next 
        self.size -= 1 
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)