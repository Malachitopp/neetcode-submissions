import copy 
class Solution:
    def numIslands2(self, m: int, n: int, positions: List[List[int]]) -> List[int]:
        output = [0] *  len(positions) 
        grid = [[0] * n for _ in range(m)]
        for i, (x, y) in enumerate(positions):
            grid[x][y] = 1 
            output[i] = self.countIslands(grid) 

        return output 

    def countIslands(self, realGrid):
        grid = copy.deepcopy(realGrid) 

        directions = [[1,0],[-1,0],[0,-1],[0,1]]
        rows, cols = len(grid), len(grid[0])
        count = 0 
        def dfs(r, c):
            grid[r][c] = 0 

            for dr, dc in directions:
                nr, nc = r+dr, c + dc 
                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] == 0:
                    continue 
                dfs(nr,nc)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    dfs(r,c) 
                    count += 1 

        return count 