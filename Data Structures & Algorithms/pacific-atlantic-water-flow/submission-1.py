class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [[1,0],[-1,0],[0,1],[0,-1]] 

        rows, cols = len(heights), len(heights[0])

        output = [] 
        atlantic = set()
        pacific = set()

        def dfs(r,c, visited):
            visited.add((r,c))    
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                # recurses uphill because we start from the ocean and work inwards, so we want to go upwards 
                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or (nr,nc) in visited or heights[nr][nc] < heights[r][c]:
                    continue 
                dfs(nr,nc, visited) 

        for c in range(cols):
            dfs(0, c, pacific)
            dfs(rows-1, c, atlantic)
        for r in range(rows):
            dfs(r, 0, pacific)
            dfs(r, cols -1, atlantic) 
        
        for (r,c) in atlantic:
            for (i,k) in pacific:
                if (r,c) == (i,k):

                    output.append((r,c)) 

                

        return output
        