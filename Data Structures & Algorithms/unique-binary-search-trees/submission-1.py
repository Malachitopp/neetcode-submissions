class Solution:
    def numTrees(self, n: int) -> int:
        cache ={} 
        def dfs(remaining):

            if remaining == 0:
                return 1 
            if remaining < 0:
                return 0 
            
            if remaining in cache:
                return cache[remaining]

            count = 0 
            for root in range(1, remaining + 1):
                count += dfs(remaining - root) * dfs(root-1)
            cache[remaining] = count
            return cache[remaining] 

        return dfs(n)
