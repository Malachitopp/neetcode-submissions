class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        occurances = {} 

        for num in nums:
            occurances[num] = occurances.get(num, 0) + 1 
        
        for values in occurances.values():
            if values > 1:
                return True 
        
        return False 