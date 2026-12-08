class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        position = {} 

        l, r = 0,0 
        output = 0 
        # we need to move l to the position where r last was + 1 
        while r < len(s):
            if s[r] in position:
                if l < position[s[r]] + 1 : 
                    l = position[s[r]] + 1 
            
            position[s[r]] = r 
            output = max(output, r - l + 1)

            r += 1 

        return output
                
