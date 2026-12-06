class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        output = [] 
        current = []

        cycle = set()
        def dfs(i):
            if len(current) >= len(nums):
                output.append(current.copy())   
                return 

               
            for num in nums:
                if num in cycle:
                    continue 
                current.append(num)
                cycle.add(num)
                dfs(i + 1)
                current.pop()
                cycle.remove(num)
              
            

        
        dfs(0)
        return output