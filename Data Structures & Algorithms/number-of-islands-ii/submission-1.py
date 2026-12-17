class Union:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.size = [1] * n
    def find(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]] 
            x = self.parent[x] 

        return x 
    def union(self,x, y):
        ra, rb = self.find(x) , self.find(y) 
        if ra == rb:
            return False 
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra 
        self.size[ra] += self.size[rb]
        self.parent[rb] = ra 
        return True 

class Solution:
    def numIslands2(self, m: int, n: int, positions: List[List[int]]) -> List[int]:
        uf = Union(m * n) 
        directions = [[1,0], [-1, 0], [0,-1], [0,1]]

        output = []
        land = set() 
            
        counter = 0 
        for position in positions:
            r, c = position
            if (r,c) in land:
                output.append(counter)
                continue 
            land.add((r,c)) 
            counter += 1 
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if nr < 0 or nc < 0 or nr >= m or nc >= n or (nr, nc) not in land:
                    continue 
                if uf.union( r * n + c, nr * n + nc):
                    counter -= 1 

            output.append(counter )

        return output 
                
