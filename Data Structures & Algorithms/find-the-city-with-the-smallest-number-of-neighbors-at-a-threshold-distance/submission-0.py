class Solution:
    def findTheCity(self, n: int, edges: List[List[int]], distanceThreshold: int) -> int:
        adj = defaultdict(list) 

        for fro, to, weight in edges:
            adj[fro].append((weight, to)) 
            adj[to].append((weight,fro))

        
        visited = set() 

        counter = 0
        output = []
        for i in range(n):
            heap = [(0,i)] # distance start 
            while heap:
                distance,city  = heapq.heappop(heap) 

                if city in visited or distance > distanceThreshold:
                    continue 

                counter += 1 
                visited.add(city) 
                for weight, desti in adj[city]:
                    if city == desti or desti in visited:
                        continue 
                    heapq.heappush(heap, (weight + distance, desti))

            output.append((counter - 1, i ))
            counter = 0 
            visited.clear() 

        output.sort(key=lambda x: (x[0], -x[1])) 
        toReturn = output[0][1] 
        smallest = output[0][0]
        for size, cit in output:
            if smallest == size:
                toReturn = max(toReturn, cit) 

        return toReturn
