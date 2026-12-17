class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        adj = defaultdict(list) 

        for (start,end), prob in zip(edges, succProb):
            adj[start].append((end, prob)) 
            adj[end].append((start,prob))

        visited = set() 
        maxHeap = [(-1, start_node)]

        while maxHeap:
            proba, node = heapq.heappop(maxHeap) 
            if node in visited:
                continue 
            if node == end_node:
                return -proba
            

            visited.add(node) 
            for nei, probability in adj[node]:
                if nei in visited:
                    continue 
                heapq.heappush(maxHeap, (probability * proba, nei))

        return 0 