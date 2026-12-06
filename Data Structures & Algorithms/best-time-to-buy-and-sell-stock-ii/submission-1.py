class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        cache = {}

        def dfs( i, holding ):
            if i >= len(prices):
                return 0 
            
            if (i, holding) in cache:
                return cache[(i,holding)] 
            
            if holding:
                sellProfit = dfs(i + 1, not holding) + prices[i]
                skip = dfs(i + 1, holding) 
                cache[(i, holding)] = max(sellProfit, skip) 

            else:
                buyLoss = dfs(i + 1 , not holding) - prices[i]
                skip = dfs(i + 1 , holding) 
                cache[(i, holding)] = max(buyLoss, skip)
            return cache[(i,holding)]

        return  dfs( 0 , False)
            