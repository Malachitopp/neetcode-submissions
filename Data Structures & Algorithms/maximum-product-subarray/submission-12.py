class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        largest = -float('inf')

        prefix = 1 
        prefixArray = []
        for i in range(len(nums)):
            prefix = nums[i] * (prefix or 1) 
            prefixArray.append(prefix)

        # [2, 8, -24] 

        suffix = 1 
        suffixArray = [] 
        for i in range(len(nums) - 1, -1, -1):
            suffix = nums[i] * (suffix or 1) 
            suffixArray.append(suffix) 
        
        
        for pre, suf in zip(prefixArray, suffixArray):
            largest = max(largest, pre, suf) 

        return largest

