class MyHashMap:

    def __init__(self):
        self.buckets = [[] for _ in range(1000)]

    def put(self, key: int, value: int) -> None:
        bucket = self.getBucket(key) 
        for i, (k,v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value) 
                return 
        bucket.append((key,value))

    def get(self, key: int) -> int:
        bucket =self.getBucket(key)
        for i, (k,v) in enumerate(bucket):
            if k == key:
                return v
            
        return -1 

    def remove(self, key: int) -> None:
        bucket = self.getBucket(key) 
        for i , (k,v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                return 
        
    def getBucket(self, key):
        return self.buckets[key % 1000] 
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)