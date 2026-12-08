class MyHashSet:

    def __init__(self):
        self.store = [0] * 31251  # number of 32 bit integers in 1000001 

    def add(self, key: int) -> None:
        self.store[key // 32] |= (self.bitmask(key))

    def remove(self, key: int) -> None:
        if self.contains(key):
            self.store[key // 32]  ^= self.bitmask(key)

    def contains(self, key: int) -> bool:
        if self.store[key // 32] & self.bitmask(key):
            return True
        return False 
    def bitmask(self, key):
        # we should turn on the bit in the position inside of the 32 bit number 
        return 1 << (key % 32) 
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)