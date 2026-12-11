class Solution:
    def shortestDistanceColor(self, colors: List[int], queries: List[List[int]]) -> List[int]:
        indices = defaultdict(list) 

        for i,color in enumerate(colors):
            indices[color].append(i)
        
        # 2 : 0, 3 

        # for each color in query we can binary search through the list and then we can pick out the answer thats closest (l) 

        def binarySearch(start, array):
            l, r = 0, len(array) - 1 
            # search through array of indices, and find the one closest to start 
            while l < r:
                mid = (l + r) // 2 
                if array[mid] < start:
                    l = mid + 1 
                else:
                    r = mid 
                
            return l 
        output = [] 
        for i, color in queries:
            positions = indices[color]
            if not positions:                       # colour never appears
                output.append(-1)
                continue

            position = binarySearch(i, positions)
            best = abs(positions[position] - i)     # entry the search landed on
            if position > 0:                        # entry just before it
                best = min(best, abs(positions[position - 1] - i))
            output.append(best)

        return output 

