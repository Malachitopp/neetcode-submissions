class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        directions = [[1,0],[-1,0],[0,-1],[0,1]]
        rows, cols = len(grid) , len(grid[0]) 


        # you want to search starting from each treasure chest, add for each function call from a treasure chest i think 
        inf = 2147483647 
        q = deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r,c))

            
        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc # move in that direction from current point
                if nr >= rows or nc >= cols or nr < 0 or nc < 0 or grid[nr][nc] != inf:
                    continue 
                grid[nr][nc] = 1 + grid[r][c]

                q.append((nr,nc))

        
        

                 