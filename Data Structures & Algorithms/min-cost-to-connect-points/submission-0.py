class Union:
    def __init__(self, n):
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
        self.parent[rb] = ra
        return True 

class Solution:
    def calculate(self, point1, point2):
        return abs(point1[0] - point2[0]) + abs(point1[1] - point2[1])

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        uf = Union(n)

        edges = [] 
        for i in range(n):
            for j in range(i + 1, n):
                cost =self.calculate(points[i], points[j])
                edges.append((cost, i, j ))
        edges.sort() 

        total = 0 
        for cost, i, j in edges:
            if uf.union(i,j):
                total += cost 
        return total 
        