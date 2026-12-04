class Solution:
    def longestPalindrome(self, s: str) -> str:
        output = ""

        longestPalindrome = 0 

        for i in range(len(s)):
            l,r = i,i 

            #odd length 
            while r < len(s) and l >= 0 and s[r] == s[l]:
                if longestPalindrome < r -l + 1: 
                    longestPalindrome = r - l + 1 
                    output =  s[l:r+1]
                r += 1 
                l -= 1

            l, r = i, i + 1
            while r < len(s) and l >= 0 and s[r] == s[l]:
                if longestPalindrome  < r - l + 1: 
                    longestPalindrome = r - l + 1 
                    output = s[l:r+1]
                r += 1
                l -= 1




        return output
            


            #even length
            