class MyHashMap:

    def __init__(self):
        self.k = 1000
        self.buckets = [[] for _ in range(self.k)]

    def put(self, key: int, value: int) -> None:
        bucket = self._bucket(key)
        for i, (k,v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return 
        bucket.append((key,value))

    def get(self, key: int) -> int:
        bucket = self._bucket(key) 
        for i, (k,v) in enumerate(bucket):
            if k == key:
                return v
        
        return -1 

    def remove(self, key: int) -> None:
        bucket = self._bucket(key)
        for i, (k,v) in enumerate(bucket):
            if k == key:
                bucket.pop(i) 
                return 
        return 
    def _bucket(self, key):
        return self.buckets[key % self.k ]
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)