class Solution:
    def maxLength(self, ribbons: List[int], k: int) -> int:
        l, r = 1, max(ribbons)
        ans = 0

        while l <= r:
            mid = (l + r) // 2
            total = 0 
            for num in ribbons:
                amountOfMid = num // mid 
                remainder = num % mid 
                total += amountOfMid
            if total < k:
                r = mid - 1 
            else:
                ans = mid
                l = mid + 1

        return ans