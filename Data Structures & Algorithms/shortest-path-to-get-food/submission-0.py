from re import S
from collections import deque 

class Solution:
    def getFood(self, grid: List[List[str]]) -> int:
        # bfs because it wants the shortest path 

        directions = [[1,0],[-1,0],[0,-1],[0,1]] 
        rows, cols = len(grid) , len(grid[0])

        q = deque() 
        startR, startC = 0 , 0 
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "*":
                    grid[r][c] = -1 
                    startR, startC = r, c 
                if grid[r][c] == "#":
                    grid[r][c] = 0 
                    q.append((r,c)) 

        minMoves = float('inf')
        # how should we mark visted without extra space ? 
        # maybe we mark it with 'V'
        while q:
            r,c = q.popleft() 
            count = 0 
           
            for dr , dc in directions:
                nr, nc = r + dr, c + dc 
                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] != "O" and grid[nr][nc] != -1 :
                    continue

                grid[nr][nc] = grid[r][c] + 1 

                q.append((nr,nc))

        return grid[startR][startC]

            