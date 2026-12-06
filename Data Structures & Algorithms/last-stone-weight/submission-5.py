class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        #to get the two heaviest stones you need a maxHeap

        stones = [-x for x in stones]
        heapq.heapify(stones)

        while stones:
            if len(stones) >= 2:
                x = heapq.heappop(stones)
                y = heapq.heappop(stones) 
            else:
                break
            if x == y:
                continue 
            if x < y:
                x -= y 
                heapq.heappush(stones,x) 

        if stones:
            return -1 * stones[0]
        
        else:
            return 0
        