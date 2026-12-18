class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        current = []
        output = [] 

        def dfs(i):
            if sum(current) == target:
                output.append(current.copy()) 
                return 
            if i >= len(nums) or sum(current) > target:
                return 
            current.append(nums[i]) 
            dfs(i ) 
            current.pop() 
            dfs(i + 1)  


        dfs(0) 
        return output 