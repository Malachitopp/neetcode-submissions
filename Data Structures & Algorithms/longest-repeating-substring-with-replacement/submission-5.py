class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxFrequency = {} 

        l, r = 0, 0 
        output = 0 
        while r < len(s):
            

            maxFrequency[s[r]] = maxFrequency.get(s[r],0) + 1 
            
            while r - l + 1 - max(maxFrequency.values()) > k:
                maxFrequency[s[l]] -= 1
                l += 1 #shorten the window and change maxFrequency 
            
            output = max(output, r - l + 1) 
            r += 1 

        
        return output 
