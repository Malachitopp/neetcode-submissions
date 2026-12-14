class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        prefix = {0: -1} 

        running = 0 
        for i, num in enumerate(nums):
            running += num 
            remainder = running % k 
            if not  remainder in prefix:
                prefix[remainder] = i 
            else:
                if i - prefix[remainder] >= 2:
                    return True 
            
        return False 

            