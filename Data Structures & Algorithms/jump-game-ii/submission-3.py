class Solution:
    def jump(self, nums: List[int]) -> int:
        res = 0
        l, r = 0, 0 

        while r < len(nums) - 1:
            longest = 0 
            # we loop through the window 
            for i in range(l, r + 1):
                longest = max(longest, i + nums[i]) 
            r = longest # move r to be the furthest out 
            #the loop breaks after r hits the end 
            l += 1 
            res += 1 # one jump 

        return res 
