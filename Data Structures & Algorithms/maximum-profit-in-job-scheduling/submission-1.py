class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        
        intervals = sorted(zip(startTime, endTime, profit))
        cache = {}

        def dfs(i):
            # returns the max profit that you can get at position i 
            if i >= len(startTime):
                return 0 
            if i in cache:
                return cache[i] 

            counter = dfs(i + 1) 

            j = i + 1 
            while j < len(intervals):
                if intervals[i][1] <= intervals[j][0]:
                    break 
                j += 1 
            counter = max(counter, intervals[i][2] + dfs(j))
            cache[i] = counter
            return counter 

        return dfs(0) 