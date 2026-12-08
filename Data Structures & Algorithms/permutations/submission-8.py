class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        

        output = [] 
        current = [] 

        def backtrack(i):
            if len(current) >= len(nums):
                output.append(current.copy()) 
                return 
            
            
            
            
            for j in range(len(nums)):
                if nums[j] in current:
                    continue 
                current.append(nums[j]) 
                backtrack(j + 1 ) 
                current.pop() 

        
        backtrack(0) 

        return output



