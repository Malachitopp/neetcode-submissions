class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        weight = sum(stones)
        target = (weight + 1) // 2 

        cache = {} 
        # when two stones collide, the result is the difference between their weights 
        # so if the total has gone past the target, or we run out of room, then we return the difference 
        def dfs(i , total ):
            # returns the smallest possible difference from position i onwards 
            if i >= len(stones) or total >= target :
                # total = this group, weight - total = second group
                # we return the difference between the two groups 
                return abs(total - (weight - total))
            
            if (i,total) in cache:
                return cache[(i,total)]
            # we can move forward or we can take this stone 
            cache[(i, total)] = min(dfs(i + 1, total + stones[i]), dfs(i + 1 , total))

            return cache[(i,total)]

        return dfs(0, 0)