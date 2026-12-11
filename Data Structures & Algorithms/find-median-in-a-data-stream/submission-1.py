class MedianFinder:

    def __init__(self):
        self.storage = [] 
        self.length = 0 

    def addNum(self, num: int) -> None:
        self.storage.append(num) 
        self.length += 1 

    def findMedian(self) -> float:
        self.storage.sort() 
        if self.length == 0:
            return 0 
        if self.length <= 2:
            total = sum(self.storage)
            return total / self.length
        
        odd: bool = self.length % 2 != 0 

        if odd:
            index = self.length  //2 
            return self.storage[index] # because its zero indexed 
        index = self.length // 2 
        before = index - 1 

        return (self.storage[index] + self.storage[before]) / 2


        