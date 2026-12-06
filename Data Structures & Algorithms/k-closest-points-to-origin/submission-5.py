class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        # min heap of structure (distance, point)

        minHeap = [] 

        for x,y in points:
            distance = x**2 + y**2 
            heapq.heappush(minHeap, (distance, (x,y)))

        output = [] 

        while k > 0:
            distance, point = heapq.heappop(minHeap) 
            output.append(point) 
            k -= 1

        return output 