class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        
        # at each fruit, we can choose to pick it or move on. Once we have picked a fruit, we can only pick that fruit again or another 
        # Once you start picking, you have to pick at every tree too
        basket = {} # counter of fruit 1 and fruit 2 

        best = 0 

        l, r = 0,0 
        while r < len(fruits):
            basket[fruits[r]] = basket.get(fruits[r],0) + 1 
            uniqueBaskets = len(basket) 

            if uniqueBaskets > 2:
                while len(basket) > 2:
                    basket[fruits[l]] -= 1
                    if basket[fruits[l]] == 0:
                        del basket[fruits[l]]
                    l += 1
            best = max(best, r - l + 1)
            r += 1 
        
        return best 




    # 1 2 3 2 2 
    # 1 2 2 1 3 2 2 2 3 2 

    # 1 2 3 2 2 2 1 

