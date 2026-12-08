class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = {} 

        def dfs(i):
            if i >= len(nums):
                return 0 
            
            if i in cache:
                return cache[i]
            longest = 1 
            for j in range(i , len(nums)):
                if nums[i] < nums[j]:
                    longest = max(longest, 1 + dfs(j)) 
            
            cache[i] = longest
            return cache[i] 

        
        return max(dfs(i) for i in range(len(nums)) )

                




            