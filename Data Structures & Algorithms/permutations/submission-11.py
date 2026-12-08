class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        

        output = [] 
        current = []    
        cycle = set() 


        def backtrack(i):
            if len(current) >= len(nums):
                output.append(current.copy()) 
                return 
            
            
            
            
            for j in range(len(nums)):
                if nums[j] in cycle:
                    continue 
                cycle.add(nums[j])
                current.append(nums[j]) 
                backtrack(j + 1 ) 
                current.pop() 
                cycle.remove(nums[j]) 

        
        backtrack(0) 

        return output



