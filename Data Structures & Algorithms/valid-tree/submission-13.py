class Union:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.size = [1] * n 
    def find(self, x ):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x] 

        return x 
    def union(self, x, y):
        ra, rb = self.find(x), self.find(y)
        if ra == rb:
            return False 
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra 
        self.size[ra] += self.size[rb] 
        self.parent[ra] = rb 
        return True 

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > n -1:
            return False 
        uf = Union(n) 
        goodEdges = set() 

        for start, end in edges:
            uf.union(start,end)

        for node in uf.parent:
            root = uf.find(node) 
            goodEdges.add(root)

        return len(goodEdges) == 1 


        
        
        