class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        # remove interval when another single interval starts at or before its left endpoint 
        # or after its right endpoint       
        # remove when it engulfs completely 

        intervals.sort(key = lambda x: (x[0], -x[1]))
        # sort so that the starts are sorted in ascending, but equal starts are sorted with the largest end first 
        stack = [intervals[0]]

        for i in range(1,len(intervals)):
            if stack[-1][0] == intervals[i][0] and stack[-1][1] < intervals[i][1]:
                stack[-1][1] = intervals[i][1]  
                continue 
            elif stack[-1][0] <= intervals[i][0] and stack[-1][1] >= intervals[i][1]:
                continue 
            stack.append(intervals[i])
         
        return len(stack)
