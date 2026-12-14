class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def validPalindrome(string, l, r):
            while l < r:
                if string[l] != string[r]:
                    return False 
                l += 1 
                r -= 1 

            return True 
        
        current = []
        output = []

        def dfs(i):
            if i >= len(s):
                output.append(current.copy()) 
                return 
            
            for j in range(i, len(s)):
                if validPalindrome(s,i, j):
                    current.append(s[i:j+1]) 
                    dfs(j + 1) 
                    current.pop() 

        dfs(0) 
        return output  

