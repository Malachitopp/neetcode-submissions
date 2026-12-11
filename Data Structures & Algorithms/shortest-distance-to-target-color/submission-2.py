class Solution:
    def shortestDistanceColor(self, colors: List[int], queries: List[List[int]]) -> List[int]:
        colorStore = defaultdict(list) 

        for i, color in enumerate(colors):
            colorStore[color].append(i) 
        
        def binarySearch(target: int, indices: List[int]) -> int:
            l,r = 0, len(indices) -1 
            while l < r:
                mid = (l + r) // 2 
                if indices[mid] < target:
                    l = mid + 1
                else:
                    r = mid 
            return l 

        output = [] 
      
        for q in queries:
            target, color = q
            
            if not colorStore[color]:
                output.append(-1) 
                continue 
                
            indexOfHash = binarySearch(target, colorStore[color] )      
            indexOfColor = colorStore[color][indexOfHash]     
            best =  abs(indexOfColor - target)
            if indexOfHash > 0:
                best = min(best, abs(colorStore[color][indexOfHash -1] - target))
            output.append(best) 
        
        return output