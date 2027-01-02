class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        
        cache = {} 

        def dfs(i, add: bool):
            if i >= len(nums):
                return 0 
            
            if (i, add) in cache:
                return cache[(i, add)] 
            
    
            if add:
                cache[(i, add)] = max(nums[i] + dfs(i + 1, False), dfs(i + 1, True))
            else:
                cache[(i, add)] = max(-nums[i] + dfs(i + 1, True), dfs(i + 1, False))
            return cache[(i, add)] 

        return dfs(0, True) 