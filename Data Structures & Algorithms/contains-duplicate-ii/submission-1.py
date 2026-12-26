class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        indices = {}

        # we will track the first appearence of a number. Every new appearance we calculate the difference
        for i, num in enumerate(nums):
            
            if num in indices:
                if i - indices[num] <= k:
                    return True 
            indices[num] = i 

        return False

