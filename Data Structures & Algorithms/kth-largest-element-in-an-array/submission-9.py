class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums) 
        toPop = len(nums) - k 

        while toPop > 0:
            heapq.heappop(nums)
            toPop -= 1 

        return nums[0]