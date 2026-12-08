from collections import defaultdict 

# we need to track the food to cuisine so that we can access the heap when only given a food 

# food --> rating | food --> cuisine --> (rating, food)

class FoodRatings:
    def __init__(self, foods: List[str], cuisines: List[str], ratings: List[int]):
        self.foodRating = {} 
        self.foodCuisine = {} 
        #heap for the cuisine and highest rated 
        self.cuisines = defaultdict(list) 
        for i in range(len(foods)):
            heapq.heappush(self.cuisines[cuisines[i]], ( -ratings[i], foods[i])) 
            self.foodRating[foods[i]] = ratings[i] 
            self.foodCuisine[foods[i]] = cuisines[i] 

    def changeRating(self, food: str, newRating: int) -> None:
        self.foodRating[food] = newRating 
        cuisine = self.foodCuisine[food] 
        heapq.heappush(self.cuisines[cuisine], (-newRating, food))

    def highestRated(self, cuisine: str) -> str:
        maxHeap = self.cuisines[cuisine]

        while maxHeap:
            rating, food = maxHeap[0] 
            # if the rating is old and hasnt been updated then its incorrect 
            if -rating == self.foodRating[food]:
                return food 
            heapq.heappop(maxHeap)
            
