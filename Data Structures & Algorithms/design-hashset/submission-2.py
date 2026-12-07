class MyHashSet:

    def __init__(self):
        self.set = [0] * 31251  

    def add(self, key: int) -> None:
        self.set[key // 32] |= self.bitmask(key)

    def remove(self, key: int) -> None:
        if self.contains(key):
            self.set[key // 32] ^= self.bitmask(key)
            # when 2 bits match you remove them so that they dont exist 

    def contains(self, key: int) -> bool:
        if self.set[key // 32] & self.bitmask(key):
            return True
        return False 
    def bitmask(self, key):
        return 1 << ( key % 32 )
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)