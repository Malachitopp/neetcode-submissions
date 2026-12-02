class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        row, col = len(grid), len(grid[0])

        output = 0

        def dfs(r, c):
            """ returns the greatest number of fish seen at point r,c""" 
            nonlocal output 

            maxFish = grid[r][c]
            grid[r][c] = 0

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if nr >= row or nc >= col or nr < 0 or nc < 0 or grid[nr][nc] == 0:
                    continue

                maxFish += dfs(nr, nc)
            return maxFish

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] != 0:
                    output = max(output, dfs(r, c))
            

        return output
