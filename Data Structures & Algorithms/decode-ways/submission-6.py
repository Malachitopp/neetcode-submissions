class Solution:
    def numDecodings(self, s: str) -> int:
        cache = {}

        def dfs(i):
            if i >= len(s):
                return 1
            if s[i] == '0':
                return 0
            if i in cache:
                return cache[i] 
            
            count = dfs(i + 1) # number of ways that you can decode 0 - 9 
            if i + 1 < len(s) and s[i] == '1':
                count += dfs(i + 2) 

            if i + 1 < len(s) and s[i] ==  '2':
                if s[i + 1 ] in '0123456':
                    count += dfs(i + 2) 
            
            cache[i] = count 
            return count 
        return dfs(0)  