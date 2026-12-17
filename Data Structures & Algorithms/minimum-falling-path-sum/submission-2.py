class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        directions = [[1,-1], [1, 0], [1,1]] 
        rows, cols = len(matrix), len(matrix[0]) 

        # min sum - bellman ford? 

        cache = {} 

        def dfs(r,c):
            if r >= rows:
                return 0
            if (r,c) in cache:
                return cache[(r,c)]

            seen = float('inf')
            for dr, dc in directions:
                nr, nc = r + dr, c + dc 
                if nc < 0 or nc >= cols:
                    continue 
                seen = min(seen, dfs(nr,nc) + matrix[r][c]) 
            cache[(r,c)] = seen 
            return seen 
        
        answer = float('inf')
        for c in range(cols):
            answer = min(answer, dfs(0, c))

        return answer 


