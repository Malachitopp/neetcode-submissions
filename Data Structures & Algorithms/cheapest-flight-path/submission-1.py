class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = defaultdict(list) 

        for fro, to, price in flights:
            adj[fro].append((to, price))
        

        numStops = {} # this will hold the cost and the number of stops for an aiport 
        minHeap = [(0, src, 0)]

        while minHeap:
            cost, airport, stopsmade = heapq.heappop(minHeap)
            
            if airport == dst:
                return cost
            
            if stopsmade > k:
                continue 
            if stopsmade >= numStops.get(airport, float('inf')):
                continue 
            numStops[airport] = stopsmade 

            for nei, price in adj[airport]:
                heapq.heappush(minHeap, (cost + price, nei, stopsmade + 1))

        return -1 
            
        

            

            

