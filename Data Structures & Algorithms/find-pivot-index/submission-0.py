class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        total = sum(nums) 

        prefix = {} 

        counter = 0

        for i, num in enumerate(nums):
            pivot = (total - num) / 2
            if pivot == counter:
                return i
            counter += num 
            

        return -1 