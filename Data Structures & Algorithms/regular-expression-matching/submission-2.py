class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        
        cache = {} 

        def dfs(i: int, j: int) -> bool:
            if i >= len(s) and j >= len(p):
                return True # we reached the end of the string, so nothing beyond can match the pattern 
            if j >= len(p):
                return False 
            
            if (i, j) in cache:
                return cache[(i,j)]

            ans: bool  = i < len(s) and (s[i] == p[j] or p[j] == '.')
            
            
            if j + 1 < len(p) and p[j+1] == "*":
                ans = (ans and dfs(i + 1, j)) or dfs(i, j + 2) 
                cache[(i,j)] = ans
                return ans
            if ans:
                ans = dfs(i + 1 , j+1)
                cache[(i,j)] = ans 
                return ans 
            ans = False 
            cache[(i,j)] = ans 
            return ans 
        
        return dfs(0,0)
                
