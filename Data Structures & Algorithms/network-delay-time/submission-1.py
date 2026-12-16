class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {c: [] for c in range(1,n+1)} 
        
        for source, target, time in times:
            adj[source].append((target,time))

        visited = set()

        heap = [(0, k)]
        res = 0 
        while heap:
            time, node = heapq.heappop(heap) 
            if node in visited:
                continue 
            res = time 
            visited.add(node) 
            for nei, nextTime in adj[node]:
                if nei in visited:
                    continue 
                heapq.heappush(heap, (nextTime + time, nei))

        return res if n == len(visited) else -1 
        