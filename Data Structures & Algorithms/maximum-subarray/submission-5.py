class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        runningSum: int = 0 

        largest = -float('inf')
        for num in nums:
            runningSum = max(num, runningSum + num)
            largest = max(largest, runningSum)

        return largest