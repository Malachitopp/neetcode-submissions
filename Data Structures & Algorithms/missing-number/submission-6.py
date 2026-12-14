class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        bitmask = 0 

        for i in range(len(nums)):
            bitmask |= 1 << nums[i] % 32

        for i in range(len(nums) + 1 ): 
            if bitmask & ( 1 << i):
                continue 
            return i 
        

