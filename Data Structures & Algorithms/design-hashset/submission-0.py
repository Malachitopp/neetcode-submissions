class MyHashSet:

    def __init__(self):
        self.hashStore = [] 

    def add(self, key: int) -> None:
        if key in self.hashStore:
            return 
        self.hashStore.append(key) 


    def remove(self, key: int) -> None:
        if key in self.hashStore:
            self.hashStore.remove(key)

    def contains(self, key: int) -> bool:
        if key in self.hashStore:
            return True 
        return False 


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)