class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        copy = queries.copy() 
        queries.sort() 
        intervals.sort() 
        heap = [] 

        res = {} 
        i = 0 
        for q in queries:
            while i < len(intervals) and intervals[i][0] <= q:
                l, r = intervals[i] # start, ending of the current interval 
                heapq.heappush(heap, (r - l + 1, r)) # push the distance , and the ending 
                i += 1 
            
            while heap and heap[0][1] < q: # while the query is out of bounds, pop everything in the heap since its going to be needed
                heapq.heappop(heap) 
            res[q] = heap[0][0] if heap else -1 

        return [ res[q] for q in copy ]


