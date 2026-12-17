class Union:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.size = [1] * n 
    def find(self, x):
        while x !=  self.parent[x]:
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
        self.parent[rb] = ra 
        return True

class Solution:
    def earliestAcq(self, logs: List[List[int]], n: int) -> int:
        uf = Union(n) 
        logs.sort() 
        groups = n
        for time, person1, person2 in logs:
             

            if uf.union(person1,person2):
                groups -= 1 
            if groups == 1:
                return time
            

        return -1 
                