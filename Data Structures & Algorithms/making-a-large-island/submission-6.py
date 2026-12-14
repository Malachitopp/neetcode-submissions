class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:
        n = len(grid)
        parent = list(range(n * n))
        size = [1] * (n * n)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> int:
            ra, rb = find(a), find(b)
            if ra == rb:
                return size[ra]
            if size[ra] > size[rb]:
                ra, rb = rb, ra
            parent[ra] = rb
            size[rb] += size[ra]
            return size[rb]

        res = 0
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    res = max(res, 1)
                    idx = r * n + c
                    if r + 1 < n and grid[r + 1][c] == 1:
                        res = max(res, union(idx, idx + n))
                    if c + 1 < n and grid[r][c + 1] == 1:
                        res = max(res, union(idx, idx + 1))

        for r in range(n):
            for c in range(n):
                if grid[r][c] == 0:
                    seen = set()
                    area = 1
                    for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                        if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 1:
                            root = find(nr * n + nc)
                            if root not in seen:
                                seen.add(root)
                                area += size[root]
                    res = max(res, area)

        return res