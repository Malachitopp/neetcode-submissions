class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        # one entry for every row 
        # start from the first row
        # c - 1 c c + 1 

        directions = [[1, 1], [1, -1], [1, 0]]
        #O(nm) i think 
        rows, cols = len(matrix), len(matrix[0]) 

        cache = {} 
        def dfs(r, c):
            if r >= rows:
                return 0 
            if  (r,c) in cache:
                return cache[(r,c)]
            best = float('inf')
            for dr, dc in directions:
                nr, nc = r + dr, c + dc 
                if nc < 0 or nc >= cols:
                    continue 

                best = min(dfs(nr,nc), best)   

            cache[(r,c)] = matrix[r][c] + best 
            return cache[(r,c)]

        minSum = float('inf') 

        for c in range(cols):
            minSum = min(minSum, dfs(0, c))

        return minSum 