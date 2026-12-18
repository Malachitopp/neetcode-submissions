class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        current = [] 
        output = [] 

        visited =set() 
        def dfs(i):
            if len(current) == len(nums):
                output.append(current.copy()) 
                return 
            
            for j in range(len(nums)):
                if nums[j] in visited:
                    continue
                visited.add(nums[j])
                current.append(nums[j])
                dfs(i + 1) 
                current.pop() 
                visited.remove(nums[j])

        dfs(0) 
        return output 