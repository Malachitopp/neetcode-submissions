class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        bitmask = 0

        # if we have a bitmask, then as we go through the array, we can turn off the numbers that appear twice by using xor and then we can return the number with the only bit left turned on 

        for num in nums:
            bitmask ^= num 

        return bitmask 

