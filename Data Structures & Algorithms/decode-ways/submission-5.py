class Solution:
    def numDecodings(self, s: str) -> int:
        #if s[i] = 1 then you can pick from 0123456789, if 2 then 0123456

        cache = {}

        def dfs(i):
            if i >= len(s):
                return 1 
            if s[i] == '0':
                return 0
            if i in cache:
                return cache[i] 
            
            ways = dfs(i + 1)

            if i + 1 < len(s) and s[i] == '1':
                ways += dfs(i + 2)

            if i + 1 < len(s) and s[i] == '2':
                if s[i + 1] in set('0123456'):
                    ways += dfs(i + 2) 
                
            cache[i] = ways 

            return cache[i] 

        return dfs(0) 
            


            