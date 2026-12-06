class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        cache = {} 

        def dfs(i, buying):
            """ return the greatest profit that you can achieve at position i"""

            if i >= len(prices):
                return 0
            
            if (i, buying) in cache:
                return cache[(i,buying)]

            # if we have the ability to buy then we can work out max between buying or moving forward 
            result = 0
            if buying:
                buy = dfs(i + 1 , not buying) - prices[i]
                cooldown = dfs(i + 1, buying)
                cache[(i, buying)] = max(buy, cooldown)
            else:
                sell = dfs( i + 2, not buying) + prices[i]
                cooldown = dfs(i + 1 , buying) 
                cache[(i, buying)] = max(sell, cooldown)
                

            
            return cache[(i, buying)]


        return dfs(0, True)