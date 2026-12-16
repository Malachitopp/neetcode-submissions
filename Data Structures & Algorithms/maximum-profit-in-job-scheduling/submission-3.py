class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        intervals = sorted(zip(startTime, endTime, profit))

        cache = {} 

        def dfs(i):
            if i >= len(intervals):
                return 0 

            if i in cache:
                return cache[i] 

            maxProfit = 0 
            j = i + 1 
            while j < len(intervals):
                if intervals[i][1]  <= intervals[j][0]:
                    break 
                j += 1 
            cache[i] = max(dfs(i + 1), dfs(j) + intervals[i][2]) 
            return cache[i] 

        return dfs(0)