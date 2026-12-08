class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [[1,0],[-1,0],[0,-1],[0,1]] 
        rows, cols = len(heights), len(heights[0])

        atlantic = set() 
        pacific = set() 
        #these will hold the coordinates that can reach each ocean respectively 
        def dfs(r,c, set):
            set.add((r,c)) 

            for dr,dc in directions:
                nr, nc = r + dr, c + dc 
                if nr < 0 or nc < 0  or nc >= cols or nr >= rows or (nr,nc) in set or heights[nr][nc] <  heights[r][c]:
                    continue 
                dfs(nr,nc, set) 

            
        for c in range(cols):
            dfs(0, c, pacific) 
            dfs(rows -1 , c, atlantic) 
        for r in range(rows):
            dfs(r, 0, pacific)
            dfs(r, cols-1, atlantic) 

        output = [] 
        for (r,c) in atlantic:
            for (i,j) in pacific:
                if (r,c) == (i,j):
                    output.append((r,c)) 
        
        return output 
