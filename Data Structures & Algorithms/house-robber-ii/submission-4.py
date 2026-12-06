class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = {} 

        def dfs(i , first):
            if first and i >= len(nums) - 1:
                return 0 

            if not first and i >= len(nums):
                return 0 

            if (i, first) in cache:
                return cache[(i, first)] 

            cache[(i, first)] = max( nums[i] + dfs( i + 2, first or i == 0 ), dfs( i + 1 , first ))

            return cache[(i, first)]

        return max( dfs(0, True), dfs(0, False))