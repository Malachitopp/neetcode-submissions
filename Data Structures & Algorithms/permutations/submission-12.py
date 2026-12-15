class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        output = []

        current = []
        visited = set()
        def backtrack(i):
            if len(current) == len(nums):
                output.append(current.copy())
                return 
            
            for num in nums:
                if num in visited:
                    continue 
                visited.add(num)
                current.append(num) 
                backtrack(i + 1) 
                current.pop() 
                visited.remove(num)

        
        backtrack(0) 
        return output 