class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        cache = {} 

        def dfs(i, owned):
            if i >= len(prices):
                return 0 

            if (i, owned) in cache:
                return cache[(i, owned)] 

            maxProf = 0 
            if owned:
                maxProf = max(dfs(i + 1, owned),prices[i] + dfs(i + 2, not owned)) 
            
            else:
                maxProf = max(dfs(i + 1, owned) ,dfs(i + 1, not owned ) - prices[i] )

            cache[(i, owned)] = maxProf
            return cache[(i, owned)]

        return dfs(0, False)