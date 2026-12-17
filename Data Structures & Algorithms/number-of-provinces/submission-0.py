class Union:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
    
    def find(self,x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]] 
            x = self.parent[x] 
        return x
    def union(self, x,y):
        rx, ry = self.find(x), self.find(y) 
        if rx != ry:
            self.parent[rx] = ry 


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


            