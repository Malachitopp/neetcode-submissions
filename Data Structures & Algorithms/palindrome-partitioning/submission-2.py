class Solution:
    def partition(self, s: str) -> List[List[str]]:
        current = []
        output = [] 

        def dfs(i):
            if i >= len(s):
                output.append(current.copy())
                return 

            for j in range(i, len(s)):

                if self.validPalindrome(i, j, s):
                    current.append(s[i:j+1])
                    dfs(j + 1) 
                    current.pop() 

        dfs(0) 
        return output

    
    def validPalindrome(self, l, r, string):
        while l < r:
            if not string[l] == string[r]:
                return False
            l += 1
            r -= 1

        return True 