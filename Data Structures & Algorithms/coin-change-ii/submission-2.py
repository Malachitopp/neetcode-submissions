class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        # track the remaining amount needed and the position we are at
        # dfs will return the number of combinations to make amount at position i

        cache = {} 

        def dfs(i, remaining):
            if remaining == 0:
                return 1
            if i >= len(coins) or remaining < 0:
                return 0 

            if (i, remaining) in cache:
                return cache[(i, remaining)]

            cache[(i,remaining)] = dfs(i + 1, remaining)  + dfs( i , remaining - coins[i])

            return cache[(i, remaining)]

        return dfs(0,amount)
