import heapq 

class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        adj = defaultdict(list) 

        for edges, prob in zip(edges, succProb):
            a, b = edges
            adj[a].append((b, prob)) 
            adj[b].append((a,prob)) 

        visited = set() 
        res = 0 

        # start to end 
        heap = [(-1,start_node)]
        while heap:
            prob, start = heapq.heappop(heap) 
            if start == end_node:
                return -prob 
            if start in visited:
                continue 
            visited.add(start) 
            for node, probability in adj[start]:
                if node == start or node in visited:
                    continue 
                heapq.heappush(heap, ( probability * prob, node)) 
            
        return 0