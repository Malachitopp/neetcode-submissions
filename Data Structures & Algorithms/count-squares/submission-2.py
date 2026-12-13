class CountSquares:

    def __init__(self):
        self.storage: dict[tuple, int] = {}

    def add(self, point: List[int]) -> None:
        pt = tuple(point)
        self.storage[pt] = self.storage.get(pt, 0) + 1 

    def count(self, point: List[int]) -> int:
        x, y = point[0], point[1] 
        res = 0 
        for (dx,dy), cnt in self.storage.items():
            if abs(x - dx) == abs(y - dy) and x != dx and y != dy:
                res += self.storage.get((x,dy),0) * self.storage.get((dx,y), 0 ) * cnt
        
        return res
        
