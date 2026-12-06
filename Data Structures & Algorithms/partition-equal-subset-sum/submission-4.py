class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # you have to split the array in two, so the sum of each array must equal half of the total sum

        total = sum(nums)
        if total % 2 != 0:
            return False 
        target = total // 2

        cache = {} 

        def dfs( i, total ):
            if total == target:
                return 1
            if i >= len(nums) or total > target:
                return 0 

            if (i, total)  in cache:
                return cache[(i, total)] 
            
            cache[(i,total)] = dfs(i+1, total + nums[i]) + dfs( i + 1, total) 
        
            return cache[(i,total)] 

        return True if dfs(0, 0) != 0 else False 