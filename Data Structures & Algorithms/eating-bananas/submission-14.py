class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxEating = max(piles) 

        minEat, maxEat = 1, maxEating
        while minEat < maxEat:
            midEat = ( minEat + maxEat ) // 2
            totalTime = 0
            for pile in piles:
                totalTime += math.ceil(pile / midEat)
            if totalTime > h:
                minEat = midEat + 1
            else:
                maxEat = midEat 

        return minEat