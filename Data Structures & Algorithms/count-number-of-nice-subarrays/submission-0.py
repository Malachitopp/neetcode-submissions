class Solution:
    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        prefix = {0: 1}
        for i, num in enumerate(nums):
            nums[i] = num % 2 

        counter = 0 
        res= 0
        for num in nums:
            counter += num
            if counter - k in prefix:
                res += prefix[counter - k]

            prefix[counter] = prefix.get(counter,0) + 1 

        return res 

