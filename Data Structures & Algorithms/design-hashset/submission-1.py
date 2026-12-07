class Node:
    def __init__(self, val = 0, next = None):
        self.val = val 
        self.next = next 

class MyHashSet:

    def __init__(self):
        self.set = [Node(0) for _ in range(10**4)]

    def add(self, key: int) -> None:
        cur = self.set[key % len(self.set)]        
        while cur.next:
            if cur.next.val == key:
                return
            cur = cur.next 
        cur.next = Node(key)
    
    def remove(self, key: int) -> None:
        cur = self.set[key % len(self.set)]
        while cur.next:
            if cur.next.val == key:
                cur.next = cur.next.next  # move to cur to be at the index of key (wrapped) then move along, and when the next node is key, you call cur.next.next 
                return 

            cur = cur.next 


    def contains(self, key: int) -> bool:
        cur = self.set[key % len(self.set)]
        while cur.next:
            if cur.next.val == key:
                return True 
            cur = cur.next 
        
        return False 


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)