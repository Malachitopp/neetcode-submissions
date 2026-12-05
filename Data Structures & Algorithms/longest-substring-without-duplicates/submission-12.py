class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l , r = 0,0 
        maxLength: int = 0
        seen: dict = {}


        while r < len(s):
            if s[r] in seen:
                l = seen[s[r]] + 1 if l < seen[s[r]] + 1 else l
            
            maxLength = max(maxLength, r - l + 1) 
            seen[s[r]] = r
            r += 1 

        return maxLength 
