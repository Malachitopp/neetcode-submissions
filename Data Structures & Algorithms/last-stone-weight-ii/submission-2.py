class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        total = sum(stones) 
        target = (total + 1) // 2 


        cache = {} 

        def dfs(i, current):
            # picking two stones, means that we basically form two groups. The min weights are the stones that get closest to the target
            if i >= len(stones) or current >= target:
                return abs(current - (total - current))

            if (i, current) in cache:
                return cache[(i, current)]
            
            cache[(i, current)] = min(dfs(i + 1, current + stones[i]), dfs(i + 1, current ))

            return cache[(i, current)]

        
        return dfs(0, 0)
