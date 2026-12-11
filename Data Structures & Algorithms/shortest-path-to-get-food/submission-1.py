from collections import deque 

class Solution:
    def getFood(self, grid: List[List[str]]) -> int:
        directions = [[1,0],[-1,0],[0,-1],[0,1]] 
        rows, cols = len(grid) , len(grid[0])

        q = deque()     
        startR, startC = 0,0 
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "*":
                    grid[r][c] = -1
                    startR, startC = r, c, 
                if grid[r][c] == "#":
                    grid[r][c] = 0 
                    q.append((r,c)) 

        while q:
            r, c = q.popleft() 
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] != 'O' and grid[nr][nc] != -1:
                    continue 
                
                grid[nr][nc] = grid[r][c] + 1 
                q.append((nr,nc))

        return  grid[startR][startC]


        
