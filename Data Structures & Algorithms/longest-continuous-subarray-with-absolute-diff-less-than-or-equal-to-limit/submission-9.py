class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        maxDifference: int  = 0
        l, r = 0, 0 
        minWindow = [] 
        maxWindow = [] 

        while r < len(nums):

            heapq.heappush(minWindow, (nums[r], r)) 
            heapq.heappush(maxWindow, (-nums[r], r))           
            while abs( -maxWindow[0][0] - minWindow[0][0]) > limit:
                l += 1 
                while minWindow[0][1] < l:
                    heapq.heappop(minWindow) 
                while maxWindow[0][1] < l:
                    heapq.heappop(maxWindow) 

            maxDifference = max(maxDifference, r - l + 1) 
            r += 1 

        return maxDifference 

    
"""
 heap = 10 
 10: 0 
 r = 1 

 heap = 10 
 if triggered 
 heap = 0 
 l = 1 
 heap = 1 
 1: 1 
 diff = 1

 heap = 2, 4
 diff = 3 
 1: 1, 2: 2, 4: 3 
 l = 2 
 
 
 
""" 