class Union:
    def __init__(self,n):
        self.parent = [i for i in range(n)]
        self.size = [1] * n 
    def find(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]] 
            x = self.parent[x] 
        return x 
    def union(self, x , y):
        ra, rb = self.find(x), self.find(y) 
        if ra == rb:
            return False 
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra 
        self.size[ra] += self.size[rb]
        self.parent[ra] = rb 
        return True 


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = Union(n)
        res = n
        for start, end in edges:
            if uf.union(start,end):
                res -= 1
        return res 
        
