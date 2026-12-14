class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        prefix = {0 : -1} 

        counter = 0 

        for i, num in enumerate(nums):
            counter += num 
            remainder = counter % k 
            if remainder in prefix:
                if i - prefix[remainder] >= 2:
                    return True 
            else:
                prefix[remainder] = i 
        return False 