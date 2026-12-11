class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        counter = newInterval[0] 

        # for each pass, decrement the counter by the start of the interval at i and then when the counter becomes negative, you insert into that position 
        i = 0
        while i < len(intervals) and intervals[i][0] < newInterval[0]:
            i += 1
        intervals.insert(i, newInterval)
                # if counter > 0:
        #     intervals.append(newInterval)




        def mergeIntervals(intervals):
            stack = [intervals[0]]
            for i in range(1, len(intervals)):
                if stack[-1][1] >= intervals[i][0] and stack[-1][1] < intervals[i][1]: #merge 
                    stack[-1][1] = intervals[i][1] 
                elif stack[-1][1] < intervals[i][0]:
                    stack.append(intervals[i]) 

            return stack

        return mergeIntervals(intervals) 
