class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        output = []
        current = []

        def dfs(i: int):
            if i >= len(s):
                output.append(current.copy()) 
                return 

            curString = "" 
            for j in range(i, len(s)):
                l, r = i , j 
                isPalindrome: bool = True
                while l < r:
                    if s[l] != s[r]:
                        isPalindrome = False 
                    l += 1 
                    r -= 1 
                if isPalindrome:
                    current.append(s[i:j+1])
                    dfs(j+ 1) 
                    current.pop() 

        dfs(0)
        return output 
                