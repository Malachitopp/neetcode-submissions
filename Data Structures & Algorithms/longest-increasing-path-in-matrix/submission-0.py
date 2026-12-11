class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        directions = [[1,0], [-1, 0], [0,-1],[0,1]]
        rows, cols = len(matrix), len(matrix[0]) 

        cache = {} 
        # dfs should return the max path you can get from position r,c 
        # we should call dfs on the part where grid[r][c] == 1 
        # 
        def dfs(r: int,c: int)-> int:

            if (r,c) in cache:
                return cache[(r,c)]

            longest: int = 1 
            for dr, dc in directions:
                nr ,nc = r + dr, c + dc 
                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or matrix[nr][nc] <= matrix[r][c]:
                    continue  
                
                longest = max(longest, 1 + dfs(nr,nc))
            
            cache[(r,c)] = longest 
            
            return cache[(r,c)] 

        output = 0 

        for r in range(rows):
            for c in range(cols):
                output = max(output, dfs(r,c))

        return output 

