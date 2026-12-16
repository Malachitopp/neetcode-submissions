class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        directions = [[1,0],[-1,0],[0,-1],[0,1]] 
        rows, cols = len(grid), len(grid[0])

        heap = [(grid[0][0], 0,0)] # time, row, col 
        visited = set() 

        while heap:
            time, row, col = heapq.heappop(heap) 
            if (row, col) == (rows - 1 ,cols - 1):
                return time 
            
            if (row, col) in visited:
                continue 
            
            visited.add((row, col)) 
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or (nr, nc) in visited:
                    continue 
                heapq.heappush(heap, (max(time, grid[nr][nc]), nr,nc ))

            
        return 0 
