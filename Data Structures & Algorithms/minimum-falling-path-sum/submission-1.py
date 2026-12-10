from re import L
class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        directions = [[1, 0], [1, -1], [1,1]] 
        rows, cols = len(matrix), len(matrix[0]) 

        cache = {} 

        # start at each index in the first row and mind the minimum that it returns 
        ans = float("inf") 

        def dfs(r,c):
            if r >= rows:
                return 0
            # dfs will return the min path for that starting index
            if (r,c) in cache:
                return cache[(r,c)]

            best = float('inf')
            for dr, dc in directions:
                nr, nc = r + dr, c + dc 
                if nc < 0 or nc >= cols:
                    continue 
                
                best = min(best, dfs(nr,nc)) 
            
            cache[(r,c)] = best + matrix[r][c] 
            return cache[(r,c)]

        for c in range(cols):
            ans = min(ans, dfs(0,c))

        return ans 
            

