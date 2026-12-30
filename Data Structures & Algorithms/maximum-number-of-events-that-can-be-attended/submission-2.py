class Solution:
    def maxEvents(self, events: List[List[int]]) -> int:
        
        minheap = [] 
        events.sort() 

        output = 0 
        day = 1
        i = 0 
        while i < len(events) or minheap: 
            if not minheap and i < len(events):
                day = max(day, events[i][0])
            while i < len(events) and events[i][0] <= day:
                heapq.heappush(minheap, events[i][1])
                i += 1 
            while minheap and minheap[0] < day:
                heapq.heappop(minheap) 
            if minheap:
                heapq.heappop(minheap) 
                output += 1  
                day += 1

        return output