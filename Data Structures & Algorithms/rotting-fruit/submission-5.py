class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [[1,0], [-1,0], [0,1],[0,-1]]
        rows, cols = len(grid), len(grid[0]) 
        

        q = deque()
        fresh = 0 

        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r,c))
                if grid[r][c] == 1:
                    fresh += 1 
        time = 0 
        while q and fresh:
            for i in range(len(q)):
                r,c =q.popleft()   
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] == 2 or grid[nr][nc] == 0:
                        continue 
                    fresh -= 1
                    
                    grid[nr][nc] = 2 
                    q.append((nr,nc))
            time += 1 


        return time if not fresh else -1