class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        copy = queries.copy()
        intervals.sort() 
        queries.sort() 
        res = {} # will hold the min distance for the query
        heap = [] 
         

        i = 0
        for q in queries:
            while i < len(intervals) and q >= intervals[i][0]: # while the current interval is possible 
                start, end = intervals[i] 
                heapq.heappush(heap, (end - start + 1, end))
                i += 1 
            
            while heap and heap[0][1] < q:
                heapq.heappop(heap) 
            
            res[q] = heap[0][0] if heap else -1 
        
        return [res[q] for q in copy]