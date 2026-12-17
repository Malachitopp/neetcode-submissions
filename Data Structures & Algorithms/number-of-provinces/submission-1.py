class Union:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.size = [1] * n 
    
    def find(self,x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]] 
            x = self.parent[x] 
        return x
    def union(self, x,y):
        ra, rb = self.find(x), self.find(y) 
        if ra == rb:
            return False 
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra 
        self.size[ra] += self.size[rb]
        self.parent[rb] = self.parent[ra]
        return True


class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected) 
        uf = Union(n)

        for r in range(len(isConnected)):
            for c in range(len(isConnected[0])):
                if isConnected[r][c]:
                    uf.union(r,c) 
        different = set()    
        for province in uf.parent:
            different.add(uf.find(province)) 

        return len(different)


            