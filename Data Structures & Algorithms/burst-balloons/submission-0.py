class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1] 

        cache = {} 

        def dfs(l : int, r: int)->int:
            if l > r: # this is because if the left has gotten longer than the right, than theres nothing to add 
                return 0 
            
            if (l,r) in cache:
                return cache[(l,r)]

            best = 0 
            for j in range(l, r + 1):
                coins = nums[l - 1] * nums[j] * nums[r + 1] 
                coins += dfs(j + 1, r) + dfs(l, j - 1)
                best = max(best, coins) 
            
            cache[(l,r)] = best
            return cache[(l,r)]

        return dfs(1, len(nums) - 2)