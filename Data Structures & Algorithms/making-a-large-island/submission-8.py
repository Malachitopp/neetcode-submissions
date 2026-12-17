from re import L
class Union:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.size = [1] * n 
    def find(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]] 
            x = self.parent[x] 
        return x
    def union(self, x ,y):
        ra, rb = self.find(x), self.find(y) 
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.size[ra] += self.size[rb] 
        self.parent[rb] = ra
        return True 

from collections import defaultdict 

class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:
        uf = Union(len(grid) * len(grid[0]))
        rows, cols = len(grid), len(grid[0])

        #r * n + c 
        directions = [[1,0],[-1,0],[0,-1],[0,1]]

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != 1:
                    continue                      # water: skip it entirely
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] != 1:
                        continue
                    uf.union(r * cols + c, nr * cols + nc)

        areas = defaultdict(set) 

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    root = uf.find(r * cols + c) 
                    area = uf.size[root]
                    areas[root] = area 
        bestArea = max(areas.values(), default=0)
        for r in range(rows):
            for c in range(cols):
                current = 1
                 
                if grid[r][c] == 0:
                    seen = set() 
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc 
                        if nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] != 1:
                            continue
                        root = uf.find(nr * cols + nc) 
                        if root in seen:
                            continue 
                        current += areas[root]
                        seen.add(root)

                    bestArea = max(bestArea, current)

        return bestArea
                        


                

                




        
