class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxLength = 0
        l =0 
        count = {}
        

        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1 # count the number of times you see s[r] 
            # while the lenght of the window is greater than k ? 
            while r - l + 1  - max(count.values()) > k:
                count[s[l]] -= 1 
                l += 1 
            maxLength = max( maxLength, r - l + 1)

        return maxLength 
