class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort() 

        stack = [intervals[0]] 

        output = 0 
        for i in range(1, len(intervals)):
            if stack[-1][1] > intervals[i][0]:
                if stack[-1][1]  > intervals[i][1]:
                    stack.pop() 
                    output += 1
                else:
                    output += 1 
                    continue 

            stack.append(intervals[i])

        return output