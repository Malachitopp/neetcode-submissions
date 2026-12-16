class Solution:
    def countPaths(self, n: int, roads: List[List[int]]) -> int:
        adj = defaultdict(list)

        for u, v, time in roads:
            adj[u].append((v, time))
            adj[v].append((u, time))

        visited = set()
        dist = {0: 0}    # best time found to each intersection
        ways = {0: 1}    # number of shortest routes to each intersection

        heap = [(0, 0)]
        while heap:
            time, intersection = heapq.heappop(heap)
            if intersection in visited:
                continue
            visited.add(intersection)

            for nei, time2 in adj[intersection]:
                if nei in visited:
                    continue
                new = time2 + time
                if new < dist.get(nei, float("inf")):
                    # strictly faster: every shortest route to nei now comes through here
                    dist[nei] = new
                    ways[nei] = ways[intersection]
                    heapq.heappush(heap, (new, nei))
                elif new == dist[nei]:
                    # equally fast: these routes are added to the ones already found
                    ways[nei] += ways[intersection]

        return ways[n - 1] % (10**9 + 7)
            
