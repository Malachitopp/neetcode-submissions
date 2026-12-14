class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False 
        
        counter = {}
        for h in hand:
            counter[h] = counter.get(h, 0) + 1 

        minHeap = list(counter.keys()) # unique hand values 
        heapq.heapify(minHeap)
        while minHeap:
            start = minHeap[0] 
            for i in range(start, start + groupSize):
                if i not in counter:
                    return False 
                counter[ i] -= 1 
                if counter[ i] == 0:
                    if  i != minHeap[0]:
                        return False 
                    heapq.heappop(minHeap) 
            
        return True 


