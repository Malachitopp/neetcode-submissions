class Solution:
    def jump(self, nums: List[int]) -> int:
        cache = {}

        def dfs(i):
            if i >= len(nums) -1 :
                return 0
            if i in cache:
                return cache[i] 

            if nums[i] == 0:
                return float('inf')
            
            res = float('inf')
            for j in range(1, nums[i] + 1 ):
                res = min(res, 1 + dfs(i + j))
            
            cache[i] = res 
            return cache[i] 
        return dfs(0) 

            