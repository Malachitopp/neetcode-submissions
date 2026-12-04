class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort() 

        output = [] 
        current = [] 

        def dfs(i):

            if sum(current) == target:
                output.append(current.copy()) 
                return 
            if i >= len(candidates) or sum(current) > target:
               
                return 
            
            
            current.append(candidates[i]) 
            dfs(i+1)
            current.pop() 
            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            dfs(i + 1)
        dfs(0) 
        return output 
