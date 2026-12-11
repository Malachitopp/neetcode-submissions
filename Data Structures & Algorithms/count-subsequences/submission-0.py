class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        
        # at every position i where, s[i] = s[j] we can either take it or move along 
        cache = {} 
        def dfs(i: int, j: int )->int:

            if j >= len(t):
                return 1 

            if i >= len(s):
                return 0 
            

            if (i, j) in cache:
                return cache[(i,j)]
            
            ways = 0 
            if s[i] == t[j]:
                ways = dfs(i+1, j+1) + dfs(i+1, j)
            else:
                ways =  dfs(i + 1 , j) 
            
            cache[(i,j)] = ways
            return cache[(i,j)]

        return dfs(0,0)
            

