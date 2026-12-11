class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        
        current = []
        output = []
        counter = {} 
        for num in nums:
            counter[num] = counter.get(num, 0) + 1

        def dfs():
            if len(current) >= len(nums):
                output.append(current.copy())
                return 

            for num in counter: 
                if counter.get(num,0) == 0:
                    continue 
                counter[num] -= 1
                current.append(num)
                dfs()
                current.pop()
                counter[num] += 1 

        dfs() 
        return output