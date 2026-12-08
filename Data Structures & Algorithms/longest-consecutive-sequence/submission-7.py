class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        validNumbers = set(nums)
        output = 0
        for num in nums:
            if num - 1 not in validNumbers:
                maxCurrent = 1
                while num + maxCurrent in validNumbers:
                    maxCurrent += 1 
                output = max(output, maxCurrent)

        return output