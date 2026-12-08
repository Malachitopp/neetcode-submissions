"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
            
        intervals.sort(key = lambda x: x.start)

        stack = []
        # stack will hold the amount of room. we add to the stack if theres a confict, otherwise we can just update the times 
        # so like [(0,40), (5, 20)]
        for i in range(len(intervals)):
            if stack and stack[0] <= intervals[i].start:
                heapq.heappop(stack) 
            heapq.heappush(stack, intervals[i].end)
            
            

        
        return len(stack)