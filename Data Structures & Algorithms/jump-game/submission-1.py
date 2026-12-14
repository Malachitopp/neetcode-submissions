class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        cache = {}

        def dfs(i):
            if i == len(nums) - 1:
                return True 
            if i >= len(nums):
                return False 
            if i in cache:
                return cache[i]

            ans = False 
            for j in range(1, nums[i] + 1):
                ans = dfs(i + j)
                if ans:
                    return True  
            
            cache[i] = ans 
            return cache[i] 

        return dfs(0)