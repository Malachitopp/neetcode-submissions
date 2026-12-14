class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        prefix = {0:1}

        res = 0 

        counter = 0 
        for num in nums:
            counter += num 
            remainder = counter % k 
            if remainder in prefix:
                res += prefix[remainder] 
            
            prefix[remainder] = prefix.get(remainder, 0) + 1 
        
        return res 
