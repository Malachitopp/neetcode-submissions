class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = defaultdict(list)

        for fro, to, price in flights:
            adj[fro].append((to, price))

        visited = {}  # airport: fewest flights used by an arrival we've expanded
        heap = [(0, src, 0)]

        while heap:
            price, airport, stopsMade = heapq.heappop(heap)

            if airport == dst:
                return price
            if stopsMade > k:
                continue
            # a later arrival is pricier, so only keep it if it has used fewer flights
            if stopsMade >= visited.get(airport, float("inf")):
                continue
            visited[airport] = stopsMade

            for desti, price2 in adj[airport]:
                heapq.heappush(heap, (price + price2, desti, stopsMade + 1))

        return -1