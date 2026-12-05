class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        positions = {}

        l, r = 0,0 
        output = 0
        while r < len(s):
            
            if s[r] in positions:
                l = positions[s[r]] + 1 if l < positions[s[r]]+1 else l
            
            positions[s[r]] = r
            output = max(output, r - l + 1) 

            r += 1 

        return output 

            