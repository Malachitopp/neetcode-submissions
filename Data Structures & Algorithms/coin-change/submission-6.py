class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        cache = {} 

        def dfs(i, total):
            if total == amount:
                return 0 
            
            if total > amount or i >= len(coins):
                return float('inf')
            
            if (i, total) in cache:
                return cache[(i, total)]

     
            cache[(i, total)] = min(1 + dfs(i, total + coins[i]), dfs(i + 1 , total ))

            return cache[(i, total )]

        return dfs(0, 0) if dfs(0, 0) != float('inf') else -1

            