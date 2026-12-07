class MyHashMap:

    def __init__(self):
        self.store = [] 

    def put(self, key: int, value: int) -> None:
        if not self.store:
            self.store.append((key,value))
            return 
            
        for key1, value1 in self.store:
            if key == key1:
                index = self.store.index((key1, value1))
                self.store[index] = (key, value)
                return 
        self.store.append((key,value)) 
    
    def get(self, key: int) -> int:
        if not self.store:
            return -1
        for key1, value1 in self.store:
            if key == key1:
                return value1 
        
        return -1

    def remove(self, key: int) -> None:
        if not self.store:
            return 
        for key1, value1 in self.store:
            if key1 == key:
                self.store.remove((key1,value1))       
                return 

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)