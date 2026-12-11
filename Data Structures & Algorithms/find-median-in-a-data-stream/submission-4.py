class MedianFinder:

    def __init__(self):
        self.left = []
        self.right = []
        heapq.heapify(self.left)
        heapq.heapify(self.right) 
        self.runningSum = 0 

    def addNum(self, num: int) -> None:
        maxLeft = self.left[0] if self.left else 0 
        minRight = self.right[0]  if self.right else 0 

        if num < -maxLeft:
            heapq.heappush(self.left, -num) 
        elif num > minRight:
            heapq.heappush(self.right, num) 
        else:
            heapq.heappush(self.right, num)
        
        lenLeft = len(self.left) 
        lenRight = len(self.right) 

        isLeftSmaller: bool = lenLeft < lenRight  and abs(lenLeft - lenRight) > 1 
        isRightSmaller: bool = lenLeft > lenRight and abs(lenLeft - lenRight) > 1 

        self.runningSum += num 

        if isLeftSmaller:
            toAdd = heapq.heappop(self.right) 
            heapq.heappush(self.left, -toAdd)
            return 
        if isRightSmaller:
            toAdd = heapq.heappop(self.left)
            heapq.heappush(self.right, -toAdd) 
            return 


    def findMedian(self) -> float:
        lenLeft = len(self.left) 
        lenRight = len(self.right) 

        total = lenLeft + lenRight 
        isOdd: bool = total % 2 != 0 

        if total <= 2:
            return self.runningSum / total if total else 0 

        if isOdd:
            if lenLeft > lenRight:
                return -self.left[0] 
            else:
                return self.right[0]
        
        return (-self.left[0] + self.right[0]) / 2
        



        
        