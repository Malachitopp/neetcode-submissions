class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        cache = {} 

        def dfs(i, remaining):
            if remaining == 0:
                return 0 
            
            if remaining < 0 or i >= len(coins):
                return float('inf')
            
            if (i, remaining) in cache:
                return cache[(i, remaining)]

     
            cache[(i, remaining)] = min(1 + dfs(i, remaining - coins[i]), dfs(i + 1 , remaining ))

            return cache[(i, remaining )]

        return dfs(0, amount) if dfs(0, amount) != float('inf') else -1

            